# Contexto do Projeto: Analise_Hr — Templates HTML
- **Gerado em:** 11/12/2026 10:21
- **Total de arquivos:** 13 (.html: 13)

## Estrutura de Diretórios
```text
Analise_Hr/
├── app/
    ├── views/
        ├── html/
            └── configuracao_global.html
            └── convite.html
            └── dashboard_powerbi.html
            └── gestao_perfis.html
            └── historico_ocorrencias.html
            └── index.html
            └── integracao_senior.html
            └── login.html
            └── mapa_assistencial.html
            └── primeiro_acesso.html
            └── programacao_assistencial.html
            └── solicitacoes_he.html
            └── visao_global.html
```

---

## Código-Fonte Completo

### Arquivo: `app/views/html/configuracao_global.html`
```html
<section id="aba-configuracao-global" class="tab-content">
    <style>
        .cg-hub-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 18px;
            margin-top: 16px;
        }

        .cg-hub-card {
            background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
            border: 1.5px solid #e2e8f0;
            border-radius: 18px;
            padding: 22px 20px;
            text-align: left;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 14px;
            transition: transform 0.18s ease, box-shadow 0.2s ease, border-color 0.2s ease;
            box-shadow: 0 6px 18px -8px rgba(15, 23, 42, 0.08);
        }

        .cg-hub-card:hover {
            transform: translateY(-3px);
            border-color: #2563eb;
            box-shadow: 0 14px 28px -10px rgba(37, 99, 235, 0.2);
        }

        .cg-hub-icon {
            width: 48px;
            height: 48px;
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .cg-hub-card h3 {
            margin: 0 0 5px 0;
            font-size: 1.02rem;
            font-weight: 800;
            color: #0f172a;
        }

        .cg-hub-card p {
            margin: 0;
            font-size: 0.8rem;
            color: #64748b;
            line-height: 1.45;
        }

        .cg-hub-cta {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-size: 0.78rem;
            font-weight: 800;
            color: #1d4ed8;
        }

        .cg-sub-pane {
            display: none;
        }

        .cg-sub-pane.active {
            display: block;
            animation: fadeIn 0.18s ease;
        }

        .cg-panel-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 18px;
            padding: 22px 24px;
            box-shadow: 0 6px 22px -8px rgba(15, 23, 42, 0.07);
        }

        .cg-panel-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            padding-bottom: 16px;
            margin-bottom: 18px;
            border-bottom: 1px solid #f1f5f9;
        }

        .cg-panel-title-group {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .cg-table-wrap {
            overflow-x: auto;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
        }

        .cg-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.84rem;
            font-variant-numeric: tabular-nums;
        }

        .cg-table th {
            background: #f8fafc;
            color: #475569;
            font-size: 0.73rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            padding: 12px 14px;
            text-align: left;
            border-bottom: 1px solid #e2e8f0;
        }

        .cg-table td {
            padding: 12px 14px;
            border-bottom: 1px solid #f1f5f9;
            color: #0f172a;
            vertical-align: middle;
        }

        .cg-table tr:last-child td {
            border-bottom: none;
        }

        .cg-table tr:hover td {
            background: #f8fafc;
        }

        .cg-badge-grupo {
            display: inline-flex;
            align-items: center;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 800;
        }

        .cg-badge-grupo.is-plantao {
            background: #fef3c7;
            color: #b45309;
            border: 1px solid #fcd34d;
        }

        .cg-badge-grupo.is-coord {
            background: #dbeafe;
            color: #1e40af;
            border: 1px solid #93c5fd;
        }

        .cg-badge-vinculo {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.73rem;
            font-weight: 700;
        }

        .cg-badge-vinculo.linked {
            background: #ecfdf5;
            color: #065f46;
            border: 1px solid #a7f3d0;
        }

        .cg-badge-vinculo.unlinked {
            background: #f1f5f9;
            color: #64748b;
            border: 1px solid #cbd5e1;
        }

        .cg-switch-label {
            position: relative;
            display: inline-block;
            width: 44px;
            height: 24px;
        }

        .cg-switch-label input {
            opacity: 0;
            width: 0;
            height: 0;
        }

        .cg-switch-slider {
            position: absolute;
            cursor: pointer;
            inset: 0;
            background-color: #cbd5e1;
            transition: 0.2s;
            border-radius: 999px;
        }

        .cg-switch-slider::before {
            position: absolute;
            content: "";
            height: 18px;
            width: 18px;
            left: 3px;
            bottom: 3px;
            background-color: #ffffff;
            transition: 0.2s;
            border-radius: 50%;
            box-shadow: 0 2px 4px rgba(15, 23, 42, 0.2);
        }

        .cg-switch-label input:checked + .cg-switch-slider {
            background-color: #10b981;
        }

        .cg-switch-label input:checked + .cg-switch-slider::before {
            transform: translateX(20px);
        }

        .cg-kanban-board {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 14px;
            margin-top: 14px;
        }

        .cg-kanban-col {
            background: #f8fafc;
            border: 1.5px solid #cbd5e1;
            border-radius: 14px;
            padding: 12px;
            min-height: 320px;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .cg-kanban-col-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 8px;
            border-bottom: 1px solid #e2e8f0;
            font-size: 0.84rem;
            font-weight: 800;
            color: #0f172a;
        }

        .cg-kanban-dropzone {
            flex: 1;
            display: flex;
            flex-direction: column;
            gap: 7px;
            min-height: 240px;
            padding: 4px;
            border-radius: 10px;
            transition: background 0.15s ease;
        }

        .cg-kanban-dropzone.drag-over {
            background: #dbeafe;
            outline: 2px dashed #2563eb;
        }

        .cg-kanban-item {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            padding: 9px 11px;
            font-size: 0.78rem;
            font-weight: 700;
            color: #1e293b;
            cursor: grab;
            box-shadow: 0 2px 5px rgba(15, 23, 42, 0.04);
        }

        .cg-kanban-item:active {
            cursor: grabbing;
        }
    </style>

    <div id="cg-pane-HUB" class="cg-sub-pane active">
        <div class="cg-panel-card">
            <div class="cg-panel-header" style="margin-bottom: 6px;">
                <div>
                    <h2 class="panel-title" style="margin-bottom: 4px;">Configuração Global do Sistema</h2>
                    <div style="font-size: 0.82rem; color: #64748b;">
                        Gerencie aprovadores de Hora Extra, vinculação de perfis, leitos físicos e agrupamentos do Mapa Assistencial
                    </div>
                </div>
            </div>

            <div class="cg-hub-grid">
                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('COORDENADORES')">
                    <div>
                        <div class="cg-hub-icon" style="background:#eff6ff; color:#1d4ed8;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                <circle cx="8.5" cy="7" r="4"></circle>
                                <polyline points="17 11 19 13 23 9"></polyline>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Definir Papéis &amp; Aprovadores</h3>
                        <p>Cadastre responsáveis de GER/COORD/SUP e PLANTÃO ADM e vincule cada nome ao perfil de usuário para receber Solicitações de Hora Extra.</p>
                    </div>
                    <span class="cg-hub-cta">Gerenciar responsáveis →</span>
                </button>

                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('LEITOS')">
                    <div>
                        <div class="cg-hub-icon" style="background:#ecfdf5; color:#059669;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M2 4v16"></path>
                                <path d="M2 8h18a2 2 0 0 1 2 2v10"></path>
                                <path d="M2 17h20"></path>
                                <path d="M6 8v9"></path>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Calibragem de Leitos</h3>
                        <p>Importe a planilha de leitos físicos e leitos PCP por setor para preenchimento automático na Programação Assistencial.</p>
                    </div>
                    <span class="cg-hub-cta" style="color:#059669;">Configurar leitos →</span>
                </button>

                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('MAPEAMENTO')">
                    <div>
                        <div class="cg-hub-icon" style="background:#fef3c7; color:#b45309;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="4" y="2" width="16" height="20" rx="2"></rect>
                                <path d="M9 22v-4h6v4"></path>
                                <path d="M8 6h.01"></path>
                                <path d="M16 6h.01"></path>
                                <path d="M12 6h.01"></path>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Mapeamento Centro de Custo</h3>
                        <p>Ative ou oculte unidades assistenciais na fachada do Mapa Assistencial e organize os grupos Kanban (UTI, Enfermaria SUS e COV).</p>
                    </div>
                    <span class="cg-hub-cta" style="color:#b45309;">Mapear unidades →</span>
                </button>

                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('CONDUTAS')">
                    <div>
                        <div class="cg-hub-icon" style="background:#f3e8ff; color:#7e22ce;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M9 11l3 3L22 4"></path>
                                <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"></path>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Condutas Assistenciais</h3>
                        <p>Personalize as opções de conduta aplicadas no Registro de Ocorrência do Mapa Assistencial.</p>
                    </div>
                    <span class="cg-hub-cta" style="color:#7e22ce;">Editar catálogo →</span>
                </button>
            </div>
        </div>
    </div>

    <div id="cg-pane-COORDENADORES" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Definir Papéis • GER/COORD/SUP e Plantão Adm</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Vincule cada nome ao respectivo perfil de usuário para que as Solicitações de Hora Extra cheguem diretamente à caixa do aprovador
                        </div>
                    </div>
                </div>

                <div style="display:flex; flex-wrap:wrap; align-items:center; gap:8px;">
                    <select id="cg-filtro-grupo-coord" class="select-control" style="width:175px;" onchange="filtrarTabelaCoordenadoresCG()">
                        <option value="TODOS">Grupo: Todos</option>
                        <option value="COORDENACAO">GER/COORD/SUP</option>
                        <option value="PLANTAO_ADM">PLANTÃO ADM</option>
                    </select>
                    <input
                        type="text"
                        id="cg-busca-coord"
                        class="input-control"
                        style="width:210px;"
                        placeholder="Filtrar nome ou usuário..."
                        oninput="filtrarTabelaCoordenadoresCG()"
                    >
                    <button type="button" class="btn btn-primary" onclick="abrirModalCoordenadorCG()">
                        + Novo Responsável
                    </button>
                </div>
            </div>

            <div class="cg-table-wrap">
                <table class="cg-table">
                    <thead>
                        <tr>
                            <th>Nome na Lista</th>
                            <th>Grupo / Papel</th>
                            <th>Perfil de Usuário Vinculado</th>
                            <th>Atualizado em</th>
                            <th style="text-align:right;">Ações</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-cg-coordenadores">
                        <tr><td colspan="5" style="text-align:center; padding:24px; color:#64748b;">Carregando lista...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <div id="cg-pane-LEITOS" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Calibragem de Leitos por Setor</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Importe a planilha atualizada de leitos físicos e leitos PCP (.xlsx, .xls ou .csv)
                        </div>
                    </div>
                </div>

                <form id="form-upload-leitos-cg" onsubmit="enviarPlanilhaLeitosCG(event)" style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                    <input type="file" id="inp-arquivo-leitos-cg" accept=".xlsx,.xls,.csv" class="input-control" style="max-width:260px; padding:6px 10px;" required>
                    <button type="submit" id="btn-upload-leitos-cg" class="btn btn-primary">Importar Planilha</button>
                </form>
            </div>

            <div class="cg-table-wrap">
                <table class="cg-table">
                    <thead>
                        <tr>
                            <th>Cód. CC</th>
                            <th>Setor / Unidade</th>
                            <th>Leitos</th>
                            <th>Leitos PCP</th>
                            <th>Total de Leitos</th>
                            <th>Atualizado em</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-cg-leitos">
                        <tr><td colspan="6" style="text-align:center; padding:24px; color:#64748b;">Carregando leitos...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <div id="cg-pane-MAPEAMENTO" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Mapeamento de Centros de Custo &amp; Agrupamento Kanban</h2>
                        <div style="font-size:0.8rem; color:#64748b;" id="lbl-resumo-mapeamento-cg">
                            Controle a visibilidade das unidades no Mapa Assistencial e organize os grupos de filtro
                        </div>
                    </div>
                </div>

                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                    <button type="button" class="btn btn-outline btn-sm" onclick="alternarSubabaConfigGlobal('KANBAN')">
                        Organizar Kanban (UTI / Enfermarias)
                    </button>
                    <button type="button" id="btn-salvar-mapeamento-cg" class="btn btn-primary btn-sm" onclick="salvarAlteracoesMapeamentoCG()">
                        Salvar Visibilidade
                    </button>
                </div>
            </div>

            <div id="container-grupos-mapeamento-cg" style="display:flex; flex-direction:column; gap:16px;">
                <div style="text-align:center; padding:28px; color:#64748b;">Carregando mapeamento...</div>
            </div>
        </div>
    </div>

    <div id="cg-pane-KANBAN" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('MAPEAMENTO')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Agrupamento Kanban do Mapa Assistencial</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Arraste e solte as unidades entre as colunas para definir os grupos de filtro do Mapa Assistencial e Integrado
                        </div>
                    </div>
                </div>

                <button type="button" id="btn-salvar-kanban-cg" class="btn btn-primary" onclick="salvarAgrupamentosKanbanCG()">
                    Salvar Kanban
                </button>
            </div>

            <div id="cg-kanban-board-container" class="cg-kanban-board"></div>
        </div>
    </div>

    <div id="cg-pane-CONDUTAS" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Catálogo de Condutas Assistenciais</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Opções exibidas no modal de Registro de Ocorrência do Mapa Assistencial
                        </div>
                    </div>
                </div>

                <button type="button" class="btn btn-primary" onclick="abrirModalCondutaCG()">
                    + Nova Conduta
                </button>
            </div>

            <div class="cg-table-wrap">
                <table class="cg-table">
                    <thead>
                        <tr>
                            <th>Nome da Conduta</th>
                            <th>Complemento Exigido</th>
                            <th>Atualizado em</th>
                            <th style="text-align:right;">Ações</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-cg-condutas">
                        <tr><td colspan="4" style="text-align:center; padding:24px; color:#64748b;">Carregando condutas...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</section>

<div id="modal-cg-coordenador" class="modal-backdrop modal-top" onclick="fecharModalCoordenadorCG()">
    <div class="modal-card" style="max-width:500px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="modal-cg-coord-titulo">Novo Responsável</h3>
                <div class="modal-info">Configure o papel e vincule ao perfil de usuário do sistema</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalCoordenadorCG()">Fechar</button>
        </div>

        <form onsubmit="salvarCoordenadorCG(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <input type="hidden" id="cg-coord-id">

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-coord-nome">Nome do Responsável *</label>
                <input
                    type="text"
                    id="cg-coord-nome"
                    class="input-control"
                    placeholder="Ex: Rafaela Marqui"
                    required
                >
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-coord-grupo">Grupo / Papel *</label>
                <select id="cg-coord-grupo" class="select-control" required>
                    <option value="GER/COORD/SUP">GER/COORD/SUP (Gerência / Coordenação / Supervisão)</option>
                    <option value="PLANTÃO ADM">PLANTÃO ADM (Plantão Administrativo)</option>
                </select>
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-coord-usuario-id">Perfil do Sistema Vinculado (para receber Solicitações de HE)</label>
                <select id="cg-coord-usuario-id" class="select-control">
                    <option value="">Sem vínculo específico (não aparece na fila individual)</option>
                </select>
                <small style="display:block; margin-top:5px; font-size:0.74rem; color:#64748b;">
                    Quando um gestor solicitar Hora Extra para este responsável, a solicitação aparecerá diretamente na fila de aprovação do usuário vinculado.
                </small>
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalCoordenadorCG()">Cancelar</button>
                <button type="submit" id="btn-salvar-cg-coord" class="btn btn-primary">Salvar Responsável</button>
            </div>
        </form>
    </div>
</div>

<div id="modal-cg-conduta" class="modal-backdrop modal-top" onclick="fecharModalCondutaCG()">
    <div class="modal-card" style="max-width:480px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="modal-cg-conduta-titulo">Nova Conduta Assistencial</h3>
                <div class="modal-info">Defina o título e o tipo de campo complementar</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalCondutaCG()">Fechar</button>
        </div>

        <form onsubmit="salvarCondutaCG(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <input type="hidden" id="cg-conduta-id">

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-conduta-nome">Nome da Conduta *</label>
                <input type="text" id="cg-conduta-nome" class="input-control" placeholder="Ex: Remanejamento interno" required>
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-conduta-complemento">Campo Complementar *</label>
                <select id="cg-conduta-complemento" class="select-control">
                    <option value="NENHUM">Nenhum (apenas seleção)</option>
                    <option value="SETORES_ORIGEM">Lista de Setores de Origem</option>
                    <option value="TEXTO_LIVRE">Campo de Texto Aberto</option>
                </select>
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalCondutaCG()">Cancelar</button>
                <button type="submit" id="btn-salvar-cg-conduta" class="btn btn-primary">Salvar Conduta</button>
            </div>
        </form>
    </div>
</div>

<script>
    let cgCoordenadoresCache = [];
    let cgUsuariosSistemaCache = [];
    let cgMapeamentoAlteracoes = new Map();
    let cgKanbanGruposState = [];
    let cgKanbanNaoAgrupadasState = [];

    function _normCG(valor) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(valor);
        }
        return String(valor || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _escHtmlCG(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _escAttrJsCG(texto) {
        return String(texto ?? "")
            .replace(/\\/g, "\\\\")
            .replace(/'/g, "\\'")
            .replace(/"/g, "&quot;");
    }

    function inicializarConfiguracaoGlobal() {
        alternarSubabaConfigGlobal("HUB");
    }

    function alternarSubabaConfigGlobal(secao) {
        document.querySelectorAll("#aba-configuracao-global .cg-sub-pane").forEach(p => p.classList.remove("active"));
        const alvo = document.getElementById(`cg-pane-${secao}`) || document.getElementById("cg-pane-HUB");
        if (alvo) alvo.classList.add("active");

        if (secao === "COORDENADORES") carregarCoordenadoresGlobal();
        else if (secao === "LEITOS") carregarLeitosFisicosGlobal();
        else if (secao === "MAPEAMENTO") carregarMapeamentoCCGlobal();
        else if (secao === "KANBAN") carregarKanbanAgrupamentosGlobal();
        else if (secao === "CONDUTAS") carregarCondutasCatalogoGlobal();
    }

    async function carregarCoordenadoresGlobal() {
        const tbody = document.getElementById("tbody-cg-coordenadores");
        if (!tbody) return;
        tbody.innerHTML = typeof window.gerarSkeletonLinhasTabelaHtml === "function"
            ? window.gerarSkeletonLinhasTabelaHtml(5, 5)
            : '<tr><td colspan="5" style="text-align:center; padding:24px; color:#64748b;">Carregando lista...</td></tr>';

        try {
            const res = await fetch("/api/root/configuracao-global/coordenadores", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; padding:24px; color:#dc2626;">${_escHtmlCG(d.mensagem)}</td></tr>`;
                return;
            }
            cgCoordenadoresCache = d.coordenadores || [];
            cgUsuariosSistemaCache = d.usuarios_sistema || [];
            popularSelectUsuariosCoordenadorCG();
            filtrarTabelaCoordenadoresCG();
        } catch (err) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar responsáveis.</td></tr>';
        }
    }

    function popularSelectUsuariosCoordenadorCG(usuarioIdSelecionado = "") {
        const sel = document.getElementById("cg-coord-usuario-id");
        if (!sel) return;
        sel.innerHTML = '<option value="">Sem vínculo específico (não aparece na fila individual)</option>' +
            cgUsuariosSistemaCache.map(u => `<option value="${Number(u.id)}">${_escHtmlCG(u.label)}</option>`).join("");
        if (usuarioIdSelecionado) {
            sel.value = String(usuarioIdSelecionado);
        }
    }

    function filtrarTabelaCoordenadoresCG() {
        const tbody = document.getElementById("tbody-cg-coordenadores");
        if (!tbody) return;

        const grupoFiltro = document.getElementById("cg-filtro-grupo-coord")?.value || "TODOS";
        const termo = _normCG(document.getElementById("cg-busca-coord")?.value || "");

        const filtrados = cgCoordenadoresCache.filter(item => {
            const isPlantao = (item.cargo_funcao || "").toUpperCase().includes("PLANT");
            if (grupoFiltro === "PLANTAO_ADM" && !isPlantao) return false;
            if (grupoFiltro === "COORDENACAO" && isPlantao) return false;
            if (!termo) return true;
            return (
                _normCG(item.nome).includes(termo) ||
                _normCG(item.cargo_funcao).includes(termo) ||
                _normCG(item.usuario_vinculado_nome).includes(termo)
            );
        });

        if (!filtrados.length) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:24px; color:#64748b;">Nenhum responsável encontrado.</td></tr>';
            return;
        }

        tbody.innerHTML = filtrados.map(item => {
            const isPlantao = (item.cargo_funcao || "").toUpperCase().includes("PLANT");
            const badgeGrupo = isPlantao
                ? '<span class="cg-badge-grupo is-plantao">PLANTÃO ADM</span>'
                : '<span class="cg-badge-grupo is-coord">GER/COORD/SUP</span>';

            const badgeVinculo = item.usuario_vinculado_nome
                ? `<span class="cg-badge-vinculo linked">✓ ${_escHtmlCG(item.usuario_vinculado_nome)}</span>`
                : '<span class="cg-badge-vinculo unlinked">Sem perfil vinculado</span>';

            return `
                <tr>
                    <td><strong>${_escHtmlCG(item.nome)}</strong></td>
                    <td>${badgeGrupo}</td>
                    <td>${badgeVinculo}</td>
                    <td style="color:#64748b; font-size:0.78rem;">${_escHtmlCG(item.atualizado_em || "--")}</td>
                    <td style="text-align:right; white-space:nowrap;">
                        <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalCoordenadorCG(${Number(item.id)})">Editar</button>
                        <button type="button" class="btn btn-danger btn-sm" onclick="excluirCoordenadorCG(${Number(item.id)}, '${_escAttrJsCG(item.nome)}')">Excluir</button>
                    </td>
                </tr>
            `;
        }).join("");
    }

    function abrirModalCoordenadorCG(coordId = null) {
        const inpId = document.getElementById("cg-coord-id");
        const inpNome = document.getElementById("cg-coord-nome");
        const selGrupo = document.getElementById("cg-coord-grupo");
        const titulo = document.getElementById("modal-cg-coord-titulo");

        if (coordId) {
            const item = cgCoordenadoresCache.find(c => c.id === coordId);
            if (!item) return;
            inpId.value = item.id;
            inpNome.value = item.nome;
            const isPlantao = (item.cargo_funcao || "").toUpperCase().includes("PLANT");
            selGrupo.value = isPlantao ? "PLANTÃO ADM" : "GER/COORD/SUP";
            popularSelectUsuariosCoordenadorCG(item.usuario_id || "");
            titulo.innerText = "Editar Responsável & Vínculo";
        } else {
            inpId.value = "";
            inpNome.value = "";
            selGrupo.value = "GER/COORD/SUP";
            popularSelectUsuariosCoordenadorCG("");
            titulo.innerText = "Novo Responsável";
        }

        document.getElementById("modal-cg-coordenador").style.display = "flex";
        setTimeout(() => inpNome.focus(), 60);
    }

    function fecharModalCoordenadorCG() {
        document.getElementById("modal-cg-coordenador").style.display = "none";
    }

    async function salvarCoordenadorCG(e) {
        e.preventDefault();
        const id = document.getElementById("cg-coord-id").value;
        const nome = document.getElementById("cg-coord-nome").value.trim();
        const cargo_funcao = document.getElementById("cg-coord-grupo").value;
        const usuario_id = document.getElementById("cg-coord-usuario-id").value || null;

        const btn = document.getElementById("btn-salvar-cg-coord");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const url = id
                ? `/api/root/configuracao-global/coordenadores/${id}`
                : "/api/root/configuracao-global/coordenadores";
            const method = id ? "PUT" : "POST";

            const res = await fetch(url, {
                method,
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nome, cargo_funcao, usuario_id }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalCoordenadorCG();
                await carregarCoordenadoresGlobal();
            }
        } catch (err) {
            mostrarToast("Erro ao salvar responsável.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Responsável";
        }
    }

    function excluirCoordenadorCG(coordId, nome) {
        abrirModalConfirmacao({
            titulo: "Excluir Responsável",
            mensagem: `Deseja remover <strong>${_escHtmlCG(nome)}</strong> da lista de autorização e solicitação de Hora Extra?`,
            textoBotao: "Excluir",
            onConfirm: async () => {
                try {
                    const res = await fetch(`/api/root/configuracao-global/coordenadores/${coordId}`, { method: "DELETE" });
                    const d = await res.json();
                    mostrarToast(d.mensagem, !d.sucesso);
                    if (d.sucesso) await carregarCoordenadoresGlobal();
                } catch (err) {
                    mostrarToast("Erro ao excluir registro.", true);
                }
            }
        });
    }

    async function carregarLeitosFisicosGlobal() {
        const tbody = document.getElementById("tbody-cg-leitos");
        if (!tbody) return;
        tbody.innerHTML = typeof window.gerarSkeletonLinhasTabelaHtml === "function"
            ? window.gerarSkeletonLinhasTabelaHtml(6, 5)
            : '<tr><td colspan="6" style="text-align:center; padding:24px; color:#64748b;">Carregando leitos...</td></tr>';

        try {
            const res = await fetch("/api/root/configuracao-global/leitos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                tbody.innerHTML = `<tr><td colspan="6" style="text-align:center; padding:24px; color:#dc2626;">${_escHtmlCG(d.mensagem)}</td></tr>`;
                return;
            }
            const lista = d.leitos || [];
            if (!lista.length) {
                tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:24px; color:#64748b;">Nenhum leito cadastrado ainda. Importe a planilha acima.</td></tr>';
                return;
            }
            tbody.innerHTML = lista.map(l => `
                <tr>
                    <td><span style="font-family:monospace; font-weight:700;">${_escHtmlCG(l.codigo_cc)}</span></td>
                    <td><strong>${_escHtmlCG(l.nome_setor)}</strong></td>
                    <td>${Number(l.qtd_leitos)}</td>
                    <td>${Number(l.qtd_leitos_pcp)}</td>
                    <td><strong style="color:#059669;">${Number(l.total_leitos)}</strong></td>
                    <td style="color:#64748b; font-size:0.78rem;">${_escHtmlCG(l.atualizado_em)}</td>
                </tr>
            `).join("");
        } catch (err) {
            tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar leitos.</td></tr>';
        }
    }

    async function enviarPlanilhaLeitosCG(e) {
        e.preventDefault();
        const inp = document.getElementById("inp-arquivo-leitos-cg");
        if (!inp.files || !inp.files.length) return;

        const formData = new FormData();
        formData.append("arquivo", inp.files[0]);

        const btn = document.getElementById("btn-upload-leitos-cg");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Importando...";

        try {
            const res = await fetch("/api/root/configuracao-global/leitos/upload", {
                method: "POST",
                body: formData,
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                inp.value = "";
                await carregarLeitosFisicosGlobal();
            }
        } catch (err) {
            mostrarToast("Erro ao enviar planilha.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Importar Planilha";
        }
    }

    async function carregarMapeamentoCCGlobal() {
        const container = document.getElementById("container-grupos-mapeamento-cg");
        if (!container) return;
        cgMapeamentoAlteracoes.clear();
        container.innerHTML = typeof window.gerarSkeletonCardsHtml === "function"
            ? window.gerarSkeletonCardsHtml(4)
            : '<div style="text-align:center; padding:28px; color:#64748b;">Carregando mapeamento...</div>';

        try {
            const res = await fetch("/api/root/configuracao-global/mapeamento-cc", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                container.innerHTML = `<div style="text-align:center; padding:24px; color:#dc2626;">${_escHtmlCG(d.mensagem)}</div>`;
                return;
            }

            document.getElementById("lbl-resumo-mapeamento-cg").innerText =
                `Total: ${d.total_unidades} unidades • Visíveis no Mapa: ${d.total_ativas} • Ocultas: ${d.total_inativas}`;

            const grupos = d.grupos || [];
            container.innerHTML = grupos.map(g => `
                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.82rem; font-weight:800; color:#1e3a8a; margin-bottom:10px;">
                        ${_escHtmlCG(g.complexo_label)} • ${_escHtmlCG(g.andar_label)}
                    </div>
                    <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(280px, 1fr)); gap:10px;">
                        ${(g.unidades || []).map(u => `
                            <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:11px; padding:10px 12px; display:flex; align-items:center; justify-content:space-between; gap:10px;">
                                <div>
                                    <div style="font-size:0.8rem; font-weight:800; color:#0f172a;">${_escHtmlCG(u.nome_unidade)}</div>
                                    <div style="font-size:0.72rem; color:#64748b;">${_escHtmlCG(u.bloco_label)} • Censo: ${Number(u.qtd_internacao_atual)} pac.</div>
                                </div>
                                <label class="cg-switch-label">
                                    <input type="checkbox" ${u.ativo_mapa ? "checked" : ""} onchange="registrarToggleMapeamentoCG('${_escAttrJsCG(u.nome_unidade)}', this.checked)">
                                    <span class="cg-switch-slider"></span>
                                </label>
                            </div>
                        `).join("")}
                    </div>
                </div>
            `).join("");
        } catch (err) {
            container.innerHTML = '<div style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar mapeamento.</div>';
        }
    }

    function registrarToggleMapeamentoCG(nomeUnidade, ativo) {
        cgMapeamentoAlteracoes.set(nomeUnidade, ativo);
    }

    async function salvarAlteracoesMapeamentoCG() {
        if (!cgMapeamentoAlteracoes.size) {
            mostrarToast("Nenhuma alteração pendente para salvar.");
            return;
        }
        const itens = Array.from(cgMapeamentoAlteracoes.entries()).map(([nome_unidade, ativo_mapa]) => ({
            nome_unidade,
            ativo_mapa,
        }));

        const btn = document.getElementById("btn-salvar-mapeamento-cg");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/root/configuracao-global/mapeamento-cc", {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ itens }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) await carregarMapeamentoCCGlobal();
        } catch (err) {
            mostrarToast("Erro ao salvar visibilidade.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Visibilidade";
        }
    }

    async function carregarKanbanAgrupamentosGlobal() {
        const board = document.getElementById("cg-kanban-board-container");
        if (!board) return;
        board.innerHTML = typeof window.gerarSkeletonCardsHtml === "function"
            ? window.gerarSkeletonCardsHtml(4)
            : '<div style="text-align:center; padding:28px; color:#64748b;">Carregando colunas Kanban...</div>';

        try {
            const res = await fetch("/api/mapa-assistencial/agrupamentos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                board.innerHTML = `<div style="text-align:center; padding:24px; color:#dc2626;">${_escHtmlCG(d.mensagem)}</div>`;
                return;
            }
            cgKanbanGruposState = d.grupos || [];
            cgKanbanNaoAgrupadasState = d.nao_agrupadas || [];
            renderizarKanbanBoardCG();
        } catch (err) {
            board.innerHTML = '<div style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar Kanban.</div>';
        }
    }

    function renderizarKanbanBoardCG() {
        const board = document.getElementById("cg-kanban-board-container");
        if (!board) return;

        const colunas = [
            { codigo: "NAO_AGRUPADAS", label: "Não Agrupadas", unidades: cgKanbanNaoAgrupadasState },
            ...cgKanbanGruposState
        ];

        board.innerHTML = colunas.map(col => `
            <div class="cg-kanban-col">
                <div class="cg-kanban-col-header">
                    <span>${_escHtmlCG(col.label)}</span>
                    <span class="pasta-qtd-pill">${(col.unidades || []).length}</span>
                </div>
                <div
                    class="cg-kanban-dropzone"
                    ondragover="event.preventDefault(); this.classList.add('drag-over');"
                    ondragleave="this.classList.remove('drag-over');"
                    ondrop="onDropKanbanCG(event, '${_escAttrJsCG(col.codigo)}', this)"
                >
                    ${(col.unidades || []).map(un => `
                        <div
                            class="cg-kanban-item"
                            draggable="true"
                            ondragstart="event.dataTransfer.setData('text/plain', '${_escAttrJsCG(un)}')"
                        >
                            ${_escHtmlCG(un)}
                        </div>
                    `).join("")}
                </div>
            </div>
        `).join("");
    }

    function onDropKanbanCG(event, destinoCodigo, zoneEl) {
        event.preventDefault();
        zoneEl.classList.remove("drag-over");
        const nomeUn = event.dataTransfer.getData("text/plain");
        if (!nomeUn) return;

        cgKanbanNaoAgrupadasState = cgKanbanNaoAgrupadasState.filter(u => u !== nomeUn);
        cgKanbanGruposState.forEach(g => {
            g.unidades = (g.unidades || []).filter(u => u !== nomeUn);
        });

        if (destinoCodigo === "NAO_AGRUPADAS") {
            cgKanbanNaoAgrupadasState.push(nomeUn);
        } else {
            const alvo = cgKanbanGruposState.find(g => g.codigo === destinoCodigo);
            if (alvo) alvo.unidades.push(nomeUn);
        }
        renderizarKanbanBoardCG();
    }

    async function salvarAgrupamentosKanbanCG() {
        const btn = document.getElementById("btn-salvar-kanban-cg");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/root/configuracao-global/agrupamentos-kanban", {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ grupos: cgKanbanGruposState }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
        } catch (err) {
            mostrarToast("Erro ao salvar Kanban.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Kanban";
        }
    }

    async function carregarCondutasCatalogoGlobal() {
        const tbody = document.getElementById("tbody-cg-condutas");
        if (!tbody) return;
        tbody.innerHTML = typeof window.gerarSkeletonLinhasTabelaHtml === "function"
            ? window.gerarSkeletonLinhasTabelaHtml(4, 4)
            : '<tr><td colspan="4" style="text-align:center; padding:24px; color:#64748b;">Carregando condutas...</td></tr>';

        try {
            const res = await fetch("/api/root/configuracao-global/condutas", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                tbody.innerHTML = `<tr><td colspan="4" style="text-align:center; padding:24px; color:#dc2626;">${_escHtmlCG(d.mensagem)}</td></tr>`;
                return;
            }
            const lista = d.condutas || [];
            const mapComp = {
                NENHUM: "Nenhum",
                SETORES_ORIGEM: "Seleção de Setores de Origem",
                TEXTO_LIVRE: "Campo de Texto Aberto",
            };
            tbody.innerHTML = lista.map(c => `
                <tr>
                    <td><strong>${_escHtmlCG(c.nome)}</strong></td>
                    <td>${_escHtmlCG(mapComp[c.tipo_complemento] || c.tipo_complemento)}</td>
                    <td style="color:#64748b; font-size:0.78rem;">${_escHtmlCG(c.atualizado_em || "--")}</td>
                    <td style="text-align:right; white-space:nowrap;">
                        <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalCondutaCG(${Number(c.id)}, '${_escAttrJsCG(c.nome)}', '${_escAttrJsCG(c.tipo_complemento)}')">Editar</button>
                        <button type="button" class="btn btn-danger btn-sm" onclick="excluirCondutaCG(${Number(c.id)}, '${_escAttrJsCG(c.nome)}')">Excluir</button>
                    </td>
                </tr>
            `).join("");
        } catch (err) {
            tbody.innerHTML = '<tr><td colspan="4" style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar condutas.</td></tr>';
        }
    }

    function abrirModalCondutaCG(id = null, nome = "", tipoComplemento = "NENHUM") {
        document.getElementById("cg-conduta-id").value = id || "";
        document.getElementById("cg-conduta-nome").value = nome || "";
        document.getElementById("cg-conduta-complemento").value = tipoComplemento || "NENHUM";
        document.getElementById("modal-cg-conduta-titulo").innerText = id ? "Editar Conduta Assistencial" : "Nova Conduta Assistencial";
        document.getElementById("modal-cg-conduta").style.display = "flex";
    }

    function fecharModalCondutaCG() {
        document.getElementById("modal-cg-conduta").style.display = "none";
    }

    async function salvarCondutaCG(e) {
        e.preventDefault();
        const id = document.getElementById("cg-conduta-id").value;
        const nome = document.getElementById("cg-conduta-nome").value.trim();
        const tipo_complemento = document.getElementById("cg-conduta-complemento").value;

        const btn = document.getElementById("btn-salvar-cg-conduta");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const url = id
                ? `/api/root/configuracao-global/condutas/${id}`
                : "/api/root/configuracao-global/condutas";
            const method = id ? "PUT" : "POST";

            const res = await fetch(url, {
                method,
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nome, tipo_complemento }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalCondutaCG();
                await carregarCondutasCatalogoGlobal();
            }
        } catch (err) {
            mostrarToast("Erro ao salvar conduta.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Conduta";
        }
    }

    function excluirCondutaCG(id, nome) {
        abrirModalConfirmacao({
            titulo: "Excluir Conduta",
            mensagem: `Deseja excluir a conduta <strong>${_escHtmlCG(nome)}</strong> do catálogo?`,
            textoBotao: "Excluir",
            onConfirm: async () => {
                try {
                    const res = await fetch(`/api/root/configuracao-global/condutas/${id}`, { method: "DELETE" });
                    const d = await res.json();
                    mostrarToast(d.mensagem, !d.sucesso);
                    if (d.sucesso) await carregarCondutasCatalogoGlobal();
                } catch (err) {
                    mostrarToast("Erro ao excluir conduta.", true);
                }
            }
        });
    }
</script>
```

### Arquivo: `app/views/html/convite.html`
```html
<section id="aba-convites" class="tab-content">
    <div class="panel">
        <div class="panel-header">
            <h2 class="panel-title">Novo Convite</h2>
            <button type="button" class="btn btn-outline" onclick="abrirModalHistoricoConvites()">Histórico</button>
        </div>

        <div class="stepper-bar" role="navigation" aria-label="Etapas do convite">
            <div class="step-item active" id="step-ind-1"><div class="step-circle">1</div><span class="step-title">Identificação &amp; Perfil</span></div>
            <div class="step-divider"></div>
            <div class="step-item" id="step-ind-2"><div class="step-circle">2</div><span class="step-title">Centros de Custo</span></div>
            <div class="step-divider"></div>
            <div class="step-item" id="step-ind-3"><div class="step-circle">3</div><span class="step-title">Conferência</span></div>
            <div class="step-divider"></div>
            <div class="step-item" id="step-ind-4"><div class="step-circle">4</div><span class="step-title">Confirmação</span></div>
        </div>

        <div id="step-pane-1" class="step-pane active">
            <div class="form-grid">
                <div class="field-group">
                    <label for="conv-cracha">Crachá *</label>
                    <input type="text" id="conv-cracha" class="input-control" placeholder="Ex: 12345" oninput="ocultarAlertaDuplicado()" onkeydown="if(event.key==='Enter'){event.preventDefault();validarEAvancarStep2();}">
                </div>
                <div class="field-group">
                    <label for="conv-email">E-mail de Envio *</label>
                    <input type="email" id="conv-email" class="input-control" required placeholder="colaborador@funfarme.com.br" onkeydown="if(event.key==='Enter'){event.preventDefault();validarEAvancarStep2();}">
                </div>
                <div class="field-group">
                    <label for="conv-perfil-id">Perfil de Acesso *</label>
                    <select id="conv-perfil-id" class="select-control" onchange="sincronizarAvisoEscopoGlobalConvite()">
                        <option value="">Carregando perfis...</option>
                    </select>
                </div>
                <div class="field-group">
                    <label for="conv-validade">Validade</label>
                    <select id="conv-validade" class="select-control">
                        <option value="3">3 dias</option>
                        <option value="7" selected>7 dias</option>
                        <option value="15">15 dias</option>
                    </select>
                </div>
            </div>

            <div id="alerta-convite-duplicado" class="alerta-duplicado-box">
                <span id="lbl-alerta-duplicado">Já existe uma hash disponível para este crachá.</span>
                <button type="button" class="btn btn-danger btn-sm" onclick="abrirModalHistoricoConvites(document.getElementById('conv-cracha').value.trim())">Gerenciar no Histórico</button>
            </div>

            <div class="step-actions" style="justify-content: flex-end;">
                <button type="button" class="btn btn-primary" id="btn-step1-next" onclick="validarEAvancarStep2()">Próximo: Selecionar Setores</button>
            </div>
        </div>

        <div id="step-pane-2" class="step-pane">
            <div class="gestor-pill-banner" id="banner-gestor-validado"><span id="lbl-gestor-validado">--</span></div>
            <div id="aviso-perfil-global-convite" style="display:none; margin-bottom:12px; padding:10px 14px; border-radius:10px; background:#eff6ff; border:1px solid #bfdbfe; color:#1e40af; font-size:0.82rem; font-weight:700;">
                Este perfil possui Visão Global (todos os setores). A seleção de Centros de Custo abaixo é opcional — você pode avançar direto.
            </div>
            <div class="field-group">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom: 8px;">
                    <label>Selecionados: <span id="lbl-qtd-ccs" style="color:var(--funfarme-blue); font-weight:800;">0</span></label>
                    <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                        <input type="text" id="busca-cc" class="input-control" style="padding: 7px 11px; font-size:0.8rem;" placeholder="Buscar setor..." oninput="filtrarCheckboxesCC()">
                        <button type="button" class="btn btn-secondary btn-sm" onclick="alternarTodosCCs(false)">Limpar</button>
                    </div>
                </div>
                <div id="lista-ccs-checkbox" class="cc-checklist"><span style="color:#64748b; font-size:0.8rem;">Carregando setores...</span></div>
            </div>
            <div class="step-actions">
                <button type="button" class="btn btn-secondary" onclick="irParaStep(1)">Voltar</button>
                <button type="button" class="btn btn-primary" id="btn-step2-next" onclick="irParaStep(3)">Próximo: Conferir</button>
            </div>
        </div>

        <div id="step-pane-3" class="step-pane">
            <div class="review-card">
                <div class="review-row"><span style="color:var(--text-muted);">Colaborador:</span><strong id="rev-gestor" style="color:var(--funfarme-blue);">--</strong></div>
                <div class="review-row"><span style="color:var(--text-muted);">Perfil:</span><strong id="rev-perfil-nome">--</strong></div>
                <div class="review-row"><span style="color:var(--text-muted);">E-mail:</span><strong id="rev-email">--</strong></div>
                <div class="review-row"><span style="color:var(--text-muted);">Validade:</span><strong id="rev-validade">--</strong></div>
                <div class="review-row" style="flex-direction: column;"><span style="color:var(--text-muted);">Setores:</span><div id="rev-ccs-lista" class="review-chips"></div></div>
            </div>
            <div class="step-actions">
                <button type="button" class="btn btn-secondary" id="btn-voltar-step3" onclick="irParaStep(2)">Voltar</button>
                <button type="button" class="btn btn-success" id="btn-gerar-convite" onclick="submeterConviteStepper()">Gerar Hash &amp; Enviar</button>
            </div>
        </div>

        <div id="step-pane-4" class="step-pane">
            <div id="step4-card" class="step4-status-card status-ok">
                <div class="step4-icon" id="step4-icon"></div>
                <h3 class="step4-title" id="step4-titulo">Hash Enviada com Sucesso!</h3>
                <p class="step4-desc" id="step4-descricao">--</p>
                <div class="step4-erro-detalhe" id="step4-erro-box" style="display:none;"></div>
                <div class="step4-hash-box">
                    <span class="codigo-destaque" id="lbl-codigo-hash">--------</span>
                    <button type="button" class="btn btn-primary btn-sm" onclick="copiarCodigo()">Copiar Hash</button>
                </div>
            </div>
            <div class="step-actions" style="justify-content: flex-end;">
                <button type="button" class="btn btn-outline" onclick="abrirModalHistoricoConvites()">Ver Histórico</button>
                <button type="button" class="btn btn-primary" onclick="resetarStepperConvite()">Novo Convite</button>
            </div>
        </div>
    </div>
</section>

<div id="modal-historico-convites" class="modal-backdrop" onclick="fecharModalHistoricoConvites()">
    <div class="modal-card modal-lg" onclick="event.stopPropagation()">
        <div class="modal-header">
            <h3>Histórico de Convites</h3>
            <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                <input type="text" id="filtro-hist-convites" class="input-control" style="padding:7px 11px; font-size:0.8rem;" placeholder="Buscar crachá, nome, perfil..." oninput="filtrarHistoricoConvites()">
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalHistoricoConvites()">Fechar</button>
            </div>
        </div>
        <div class="modal-body-scroll table-wrapper">
            <table>
                <thead><tr><th>Crachá</th><th>Colaborador</th><th>Perfil</th><th>E-mail</th><th>Setores</th><th>Status</th><th>Expira em</th><th>Ações</th></tr></thead>
                <tbody id="tbody-convites"></tbody>
            </table>
        </div>
    </div>
</div>

<script>
    let listaConvitesCache = [];
    let gestorValidadoAtual = null;
    let perfisConviteCache = [];

    function _normalizarTextoConvite(str) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(str);
        }
        return String(str || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _obterPerfilSelecionadoConvite() {
        const perfilIdSel = parseInt(document.getElementById("conv-perfil-id")?.value || "0", 10);
        return perfisConviteCache.find(p => Number(p.id) === perfilIdSel) || null;
    }

    function _perfilTemEscopoGlobalConvite(perfilObj) {
        if (perfilObj && (perfilObj.escopo_global || perfilObj.is_superadmin || perfilObj.codigo === "ROOT")) {
            return true;
        }
        const avisoEl = document.getElementById("aviso-perfil-global-convite");
        return Boolean(avisoEl && avisoEl.style.display === "block");
    }

    function sincronizarAvisoEscopoGlobalConvite() {
        const perfilObj = _obterPerfilSelecionadoConvite();
        const ehGlobal = Boolean(perfilObj && (perfilObj.escopo_global || perfilObj.is_superadmin || perfilObj.codigo === "ROOT"));
        const avisoGlobal = document.getElementById("aviso-perfil-global-convite");
        const btnNextStep2 = document.getElementById("btn-step2-next");

        if (avisoGlobal) {
            avisoGlobal.style.display = ehGlobal ? "block" : "none";
        }
        if (btnNextStep2) {
            btnNextStep2.innerText = ehGlobal
                ? "Próximo: Conferir (Acesso Global)"
                : "Próximo: Conferir";
        }
        if (gestorValidadoAtual) {
            document.getElementById("lbl-gestor-validado").innerText =
                `${gestorValidadoAtual.cracha} — ${gestorValidadoAtual.nome} • Perfil: ${perfilObj ? perfilObj.nome : "Gestor Operacional"}` +
                (ehGlobal ? " (Visão Global)" : "");
        }
    }

    function ocultarAlertaDuplicado() {
        const box = document.getElementById("alerta-convite-duplicado");
        if (box) box.style.display = "none";
    }

    async function carregarPerfisParaConvite() {
        const sel = document.getElementById("conv-perfil-id");
        if (!sel) return;
        const valorAnterior = sel.value;
        try {
            const res = await fetch("/api/root/perfis-acesso", { cache: "no-store" });
            const d = await res.json();
            if (d.sucesso && Array.isArray(d.perfis)) {
                perfisConviteCache = d.perfis;
                const perfilGestor = perfisConviteCache.find(p => p.codigo === "GESTOR");
                sel.innerHTML = perfisConviteCache.map(p =>
                    `<option value="${p.id}" ${(!valorAnterior && perfilGestor && p.id === perfilGestor.id) ? "selected" : ""}>${p.nome}</option>`
                ).join("");
                if (valorAnterior && perfisConviteCache.some(p => String(p.id) === String(valorAnterior))) {
                    sel.value = valorAnterior;
                }
                sincronizarAvisoEscopoGlobalConvite();
            }
        } catch (_) {}
    }

    async function validarEAvancarStep2() {
        const crachaInput = document.getElementById("conv-cracha");
        const emailInput = document.getElementById("conv-email");
        const cracha = crachaInput.value.trim();
        const email = emailInput.value.trim();
        ocultarAlertaDuplicado();

        if (!cracha) {
            mostrarToast("Informe o crachá do colaborador.", true);
            crachaInput.focus();
            return;
        }
        if (!email || !email.includes("@")) {
            mostrarToast("Informe um e-mail válido para envio.", true);
            emailInput.focus();
            return;
        }

        const btn = document.getElementById("btn-step1-next");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Validando...";

        try {
            const res = await fetch(`/api/colaboradores/${encodeURIComponent(cracha)}`, { cache: "no-store" });
            const textoResposta = await res.text();
            let d = {};
            try {
                d = textoResposta ? JSON.parse(textoResposta) : {};
            } catch (_) {
                mostrarToast(`Erro ${res.status} ao validar crachá no servidor.`, true);
                return;
            }

            if (!res.ok || !d.sucesso) {
                if (d.convite_duplicado) {
                    const box = document.getElementById("alerta-convite-duplicado");
                    const lbl = document.getElementById("lbl-alerta-duplicado");
                    if (lbl) lbl.innerText = d.mensagem;
                    if (box) box.style.display = "flex";
                }
                mostrarToast(d.mensagem || `Não foi possível validar o crachá (${res.status}).`, true);
                return;
            }

            gestorValidadoAtual = d.colaborador;
            await carregarCentrosCusto();
            sincronizarAvisoEscopoGlobalConvite();
            irParaStep(2);
        } catch (e) {
            mostrarToast("Falha de comunicação ao validar crachá.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Próximo: Selecionar Setores";
        }
    }

    async function irParaStep(step) {
        if (step === 3) {
            if (!perfisConviteCache.length) {
                await carregarPerfisParaConvite();
            }
            const perfilObj = _obterPerfilSelecionadoConvite();
            const ehGlobal = _perfilTemEscopoGlobalConvite(perfilObj);
            const selecionados = Array.from(document.querySelectorAll('input[name="ccs_selecionados"]:checked'));

            if (!ehGlobal && !selecionados.length) {
                mostrarToast("Selecione pelo menos um Centro de Custo.", true);
                return;
            }

            const validadeDias = document.getElementById("conv-validade").value;
            document.getElementById("rev-gestor").innerText = gestorValidadoAtual
                ? `${gestorValidadoAtual.cracha} — ${gestorValidadoAtual.nome}`
                : document.getElementById("conv-cracha").value.trim();
            document.getElementById("rev-perfil-nome").innerText = perfilObj ? perfilObj.nome : "Gestor Operacional";
            document.getElementById("rev-email").innerText = document.getElementById("conv-email").value.trim();
            document.getElementById("rev-validade").innerText = `${validadeDias} dias`;
            document.getElementById("rev-ccs-lista").innerHTML = selecionados.length
                ? selecionados.map(cb => `<span class="review-chip">${cb.parentElement.querySelector("span").innerText}</span>`).join("")
                : (ehGlobal
                    ? '<span class="review-chip">Acesso Global (Todos os Setores)</span>'
                    : '<span class="review-chip">Nenhum setor selecionado</span>');
        }

        for (let i = 1; i <= 4; i++) {
            const pane = document.getElementById(`step-pane-${i}`);
            const ind = document.getElementById(`step-ind-${i}`);
            if (pane) pane.classList.toggle("active", i === step);
            if (ind) {
                ind.classList.toggle("active", i === step);
                ind.classList.toggle("completed", i < step);
            }
        }
    }

    function resetarStepperConvite() {
        gestorValidadoAtual = null;
        document.getElementById("conv-cracha").value = "";
        document.getElementById("conv-email").value = "";
        document.getElementById("conv-validade").value = "7";
        document.getElementById("busca-cc").value = "";
        ocultarAlertaDuplicado();
        alternarTodosCCs(false);
        filtrarCheckboxesCC();
        sincronizarAvisoEscopoGlobalConvite();
        irParaStep(1);
    }

    async function submeterConviteStepper() {
        const cracha = document.getElementById("conv-cracha").value.trim();
        const email_destino = document.getElementById("conv-email").value.trim();
        const dias_validade = parseInt(document.getElementById("conv-validade").value || "7", 10);
        const perfil_id = parseInt(document.getElementById("conv-perfil-id")?.value || "0", 10) || null;
        const centros_custo_ids = Array.from(document.querySelectorAll('input[name="ccs_selecionados"]:checked'))
            .map(cb => parseInt(cb.value, 10));

        const btn = document.getElementById("btn-gerar-convite");
        const btnVoltar = document.getElementById("btn-voltar-step3");
        btn.disabled = true;
        btn.classList.add("is-loading");
        if (btnVoltar) btnVoltar.disabled = true;
        btn.innerText = "Gerando e Enviando...";

        try {
            const res = await fetch("/api/convites", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ cracha, email_destino, dias_validade, perfil_id, centros_custo_ids })
            });
            const data = await res.json();
            if (res.ok && data.sucesso) {
                document.getElementById("lbl-codigo-hash").innerText = data.codigo_ativacao;
                document.getElementById("step4-card").className = `step4-status-card ${data.email_enviado ? "status-ok" : "status-warn"}`;
                document.getElementById("step4-icon").innerHTML = data.email_enviado
                    ? `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>`
                    : `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>`;
                document.getElementById("step4-titulo").innerText = data.email_enviado ? "Hash Gerada e Enviada!" : "Hash Gerada (Falha no E-mail)";
                document.getElementById("step4-descricao").innerHTML = `Convite (${data.perfil_nome || ""}) de <strong>${data.colaborador}</strong> para <strong>${email_destino}</strong>.`;
                const erroBox = document.getElementById("step4-erro-box");
                erroBox.style.display = data.email_enviado ? "none" : "block";
                erroBox.innerText = data.erro_envio || "";
                irParaStep(4);
                carregarMetricasRoot();
            } else {
                mostrarToast(data.mensagem || "Erro ao gerar convite.", true);
            }
        } catch (e) {
            mostrarToast("Erro de comunicação.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            if (btnVoltar) btnVoltar.disabled = false;
            btn.innerText = "Gerar Hash & Enviar";
        }
    }

    function atualizarContadorCCs() {
        const lbl = document.getElementById("lbl-qtd-ccs");
        if (lbl) lbl.innerText = document.querySelectorAll('input[name="ccs_selecionados"]:checked').length;
    }

    async function carregarCentrosCusto() {
        await carregarPerfisParaConvite();
        const box = document.getElementById("lista-ccs-checkbox");
        if (!box || box.dataset.carregado === "1") return;
        const ccs = await garantirCCsCarregados();
        if (ccs.length) {
            box.dataset.carregado = "1";
            box.innerHTML = ccs.map(cc => `<label class="cc-item" data-texto="${_normalizarTextoConvite(`${cc.codigo_cc} ${cc.nome}`)}"><input type="checkbox" name="ccs_selecionados" value="${cc.id}" onchange="atualizarContadorCCs()"><span><strong>${cc.codigo_cc}</strong> - ${cc.nome}</span></label>`).join("");
        }
    }

    function filtrarCheckboxesCC() {
        const t = _normalizarTextoConvite(document.getElementById("busca-cc").value);
        document.querySelectorAll("#lista-ccs-checkbox .cc-item").forEach(el => {
            el.style.display = el.dataset.texto.includes(t) ? "flex" : "none";
        });
    }

    function alternarTodosCCs(m) {
        document.querySelectorAll('input[name="ccs_selecionados"]').forEach(cb => cb.checked = m);
        atualizarContadorCCs();
    }

    function copiarCodigo() {
        navigator.clipboard.writeText(document.getElementById("lbl-codigo-hash").innerText);
        mostrarToast("Hash copiada!");
    }

    function abrirModalHistoricoConvites(f = "") {
        const inp = document.getElementById("filtro-hist-convites");
        if (inp) inp.value = f;
        document.getElementById("modal-historico-convites").style.display = "flex";
        carregarConvites();
    }

    function fecharModalHistoricoConvites() {
        document.getElementById("modal-historico-convites").style.display = "none";
    }

    async function carregarConvites() {
        const tbody = document.getElementById("tbody-convites");
        if (!tbody) return;
        tbody.innerHTML = typeof window.gerarSkeletonLinhasTabelaHtml === "function"
            ? window.gerarSkeletonLinhasTabelaHtml(8, 5)
            : '<tr><td colspan="8" style="text-align:center; color:#64748b;">Carregando convites...</td></tr>';
        const res = await fetch("/api/convites", { cache: "no-store" });
        const data = await res.json();
        if (data.sucesso) {
            listaConvitesCache = data.convites;
            filtrarHistoricoConvites();
        }
    }

    function filtrarHistoricoConvites() {
        const termo = _normalizarTextoConvite(document.getElementById("filtro-hist-convites").value);
        renderizarHistoricoConvites(listaConvitesCache.filter(c =>
            _normalizarTextoConvite(c.cracha).includes(termo) ||
            _normalizarTextoConvite(c.colaborador).includes(termo) ||
            _normalizarTextoConvite(c.perfil_nome || "").includes(termo) ||
            _normalizarTextoConvite(c.email_destino).includes(termo) ||
            _normalizarTextoConvite(c.centros_custo.join(" ")).includes(termo) ||
            _normalizarTextoConvite(c.status).includes(termo)
        ));
    }

    function renderizarHistoricoConvites(lista) {
        const tbody = document.getElementById("tbody-convites");
        if (!lista.length) {
            tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;">Nenhum convite encontrado.</td></tr>';
            return;
        }
        tbody.innerHTML = lista.map(c => {
            const pill = c.status === "DISPONIVEL" ? "pill-disponivel" : (c.status === "UTILIZADO" ? "pill-utilizado" : "pill-expirado");
            const acoes = c.status === "DISPONIVEL"
                ? `<div class="acoes-row"><button type="button" class="btn btn-primary btn-sm" onclick="reenviarConvite(${c.id}, this)">Reenviar</button><button type="button" class="btn btn-danger btn-sm" onclick="removerConvite(${c.id}, '${c.cracha}', this)">Remover</button></div>`
                : (c.status === "EXPIRADO" ? `<button type="button" class="btn btn-danger btn-sm" onclick="removerConvite(${c.id}, '${c.cracha}', this)">Remover</button>` : "—");
            return `<tr><td><strong>${c.cracha}</strong></td><td>${c.colaborador}</td><td><span class="status-pill pill-gestor-badge">${c.perfil_nome || "Gestor"}</span></td><td>${c.email_destino}</td><td>${c.centros_custo.join(", ") || "Global"}</td><td><span class="status-pill ${pill}">${c.status}</span></td><td>${c.expira_em}</td><td>${acoes}</td></tr>`;
        }).join("");
    }

    async function reenviarConvite(id, btn) {
        const txtOrig = btn.innerText;
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Enviando...";
        try {
            const res = await fetch(`/api/convites/${id}/reenviar`, { method: "POST" });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) carregarConvites();
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = txtOrig;
        }
    }

    function removerConvite(id, cracha, btn) {
        abrirModalConfirmacao({
            titulo: "Remover Hash",
            mensagem: `Remover hash do crachá <strong>${cracha}</strong>?`,
            textoBotao: "Sim, Remover",
            onConfirm: async () => {
                if (btn) btn.disabled = true;
                const res = await fetch(`/api/convites/${id}`, { method: "DELETE" });
                const d = await res.json();
                mostrarToast(d.mensagem, !d.sucesso);
                if (d.sucesso) {
                    ocultarAlertaDuplicado();
                    carregarConvites();
                    carregarMetricasRoot();
                }
            }
        });
    }
</script>
```

### Arquivo: `app/views/html/dashboard_powerbi.html`
```html
<section id="aba-dashboard" class="tab-content">
    <div class="dashboard-pbi-card">
        <div class="dashboard-pbi-header">
            <div class="dashboard-pbi-title-group">
                <h2>Dashboard Executivo — Análise de Hora Extra</h2>
                <p>Indicadores consolidados de ausências, coberturas de hora extra e redimensionamento de equipes.</p>
            </div>

            <div class="dashboard-pbi-actions">
                <button type="button" class="btn-pbi-secondary" onclick="abrirPowerBITelaCheia()">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <polyline points="15 3 21 3 21 9"></polyline>
                        <polyline points="9 21 3 21 3 15"></polyline>
                        <line x1="21" y1="3" x2="14" y2="10"></line>
                        <line x1="3" y1="21" x2="10" y2="14"></line>
                    </svg>
                    <span>Tela Cheia</span>
                </button>

                <button type="button" class="btn-pbi-primary" onclick="abrirPowerBINovaAba()">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                        <polyline points="15 3 21 3 21 9"></polyline>
                        <line x1="10" y1="14" x2="21" y2="3"></line>
                    </svg>
                    <span>Abrir em Nova Aba</span>
                </button>
            </div>
        </div>

        <div class="dashboard-pbi-frame-wrap" style="position:relative;">
            <div id="pbi-skeleton-overlay" style="position:absolute; inset:0; background:#f8fafc; padding:20px; display:flex; flex-direction:column; gap:14px; z-index:2;">
                <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(180px, 1fr)); gap:12px;">
                    <div class="skeleton-box" style="height:84px; border-radius:12px;"></div>
                    <div class="skeleton-box" style="height:84px; border-radius:12px;"></div>
                    <div class="skeleton-box" style="height:84px; border-radius:12px;"></div>
                    <div class="skeleton-box" style="height:84px; border-radius:12px;"></div>
                </div>
                <div class="skeleton-box" style="flex:1; border-radius:14px;"></div>
            </div>
            <iframe
                id="iframe-powerbi-he"
                title="Dashboard Power BI - Análise de Hora Extra"
                src=""
                frameborder="0"
                allowFullScreen="true"
                onload="ocultarSkeletonPowerBI()">
            </iframe>
        </div>
    </div>
</section>

<script>
    let _cacheUrlPowerBI = null;

    function ocultarSkeletonPowerBI() {
        const iframe = document.getElementById("iframe-powerbi-he");
        const overlay = document.getElementById("pbi-skeleton-overlay");
        if (iframe && iframe.getAttribute("src") && overlay) {
            overlay.style.display = "none";
        }
    }

    async function _obterUrlPowerBISegura() {
        if (_cacheUrlPowerBI) return _cacheUrlPowerBI;

        const resp = await fetch("/api/dashboard/powerbi-url", {
            method: "GET",
            cache: "no-store"
        });
        const data = await resp.json().catch(() => ({}));

        if (!resp.ok || !data.sucesso || !data.url) {
            throw new Error(data.mensagem || "Acesso negado ao Dashboard Power BI.");
        }

        _cacheUrlPowerBI = data.url;
        return _cacheUrlPowerBI;
    }

    async function inicializarAbaDashboard() {
        const iframe = document.getElementById("iframe-powerbi-he");
        if (!iframe || iframe.getAttribute("src")) return;

        try {
            const url = await _obterUrlPowerBISegura();
            iframe.setAttribute("src", url);
        } catch (err) {
            const overlay = document.getElementById("pbi-skeleton-overlay");
            if (overlay) {
                overlay.innerHTML = `<div style="margin:auto; text-align:center; color:#dc2626; font-weight:700;">${err.message}</div>`;
            }
            if (typeof mostrarToast === "function") {
                mostrarToast(err.message, true);
            }
        }
    }

    async function abrirPowerBITelaCheia() {
        await inicializarAbaDashboard();
        const iframe = document.getElementById("iframe-powerbi-he");
        if (!iframe) return;

        if (iframe.requestFullscreen) {
            iframe.requestFullscreen();
        } else if (iframe.webkitRequestFullscreen) {
            iframe.webkitRequestFullscreen();
        }
    }

    async function abrirPowerBINovaAba() {
        try {
            const url = await _obterUrlPowerBISegura();
            window.open(url, "_blank", "noopener,noreferrer");
        } catch (err) {
            if (typeof mostrarToast === "function") {
                mostrarToast(err.message, true);
            }
        }
    }
</script>
```

### Arquivo: `app/views/html/gestao_perfis.html`
```html
<section id="aba-gestores" class="tab-content">
    <div class="panel">
        <div class="panel-header" style="border-bottom: 1px solid #e2e8f0; padding-bottom: 16px; margin-bottom: 18px;">
            <div>
                <h2 class="panel-title" style="margin-bottom: 4px;">Gestão de Perfis e Permissões</h2>
                <div style="font-size: 0.8rem; color: #64748b;">
                    Crie perfis personalizados marcando os botões permitidos e vincule aos usuários do sistema
                </div>
            </div>

            <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
                <button type="button" id="btn-tab-gp-usuarios" class="btn btn-primary" onclick="alternarSubabaGestaoPerfis('USUARIOS')">
                    Usuários Vinculados
                </button>
                <button type="button" id="btn-tab-gp-perfis" class="btn btn-outline" onclick="alternarSubabaGestaoPerfis('PERFIS')">
                    Perfis Personalizados
                </button>
            </div>
        </div>

        <div id="gp-pane-usuarios">
            <div class="filters-row" style="justify-content: space-between; margin-bottom: 14px;">
                <input type="text" id="filtro-perfis" class="input-control" style="min-width: 280px;" placeholder="Buscar crachá, nome, perfil ou setor..." oninput="filtrarTabelaPerfis()">
                <button type="button" id="btn-atualizar-perfis" class="btn btn-outline" onclick="carregarGestores()">Atualizar</button>
            </div>

            <div class="table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th style="width: 100px;">Crachá</th>
                            <th>Usuário</th>
                            <th style="width: 190px;">Perfil de Acesso</th>
                            <th>Centros de Custo</th>
                            <th style="width: 120px;">Status</th>
                            <th style="width: 140px; text-align: right;">Ações</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-gestores">
                        <tr><td colspan="6" style="text-align:center; color:#64748b;">Carregando usuários...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div id="gp-pane-perfis" style="display:none;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:16px;">
                <div style="font-size:0.84rem; color:#475569;">
                    Cada perfil define quais <strong>botões/telas</strong> aparecem no menu e se o acesso é <strong>Global</strong> ou restrito aos <strong>Centros de Custo</strong> do usuário.
                </div>
                <button type="button" class="btn btn-success" onclick="abrirModalCriarOuEditarPerfilAcesso()">
                    + Novo Perfil Personalizado
                </button>
            </div>

            <div id="grid-perfis-personalizados" style="display:grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap:14px;">
                <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:55%;"></div><div class="skeleton-line" style="width:85%;"></div></div>
                <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:55%;"></div><div class="skeleton-line" style="width:85%;"></div></div>
            </div>
        </div>
    </div>
</section>

<div id="modal-crud-perfil-acesso" class="modal-backdrop" onclick="fecharModalPerfilAcesso()">
    <div class="modal-card modal-lg" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="modal-pa-titulo">Novo Perfil Personalizado</h3>
                <div class="modal-info">Marque os botões e recursos que este perfil poderá acessar</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalPerfilAcesso()">Fechar</button>
        </div>

        <form onsubmit="salvarPerfilAcesso(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:16px;">
            <input type="hidden" id="pa-id">

            <div style="display:grid; grid-template-columns: 1.2fr 1.8fr; gap:12px;">
                <div class="field-group" style="margin:0;">
                    <label for="pa-nome">Nome do Perfil *</label>
                    <input type="text" id="pa-nome" class="input-control" placeholder="Ex: Plantão Administrativo" required minlength="3">
                </div>

                <div class="field-group" style="margin:0;">
                    <label for="pa-descricao">Descrição (opcional)</label>
                    <input type="text" id="pa-descricao" class="input-control" placeholder="Ex: Acesso ao Mapa Assistencial, Solicitações HE e Ocorrências">
                </div>
            </div>

            <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:12px; padding:12px 14px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                <div>
                    <div style="font-size:0.84rem; font-weight:800; color:#0f172a;">Escopo de Setores / Centros de Custo</div>
                    <div style="font-size:0.75rem; color:#64748b;">
                        Se desmarcado, o usuário verá apenas os Centros de Custo vinculados ao seu cadastro.
                    </div>
                </div>
                <label style="display:inline-flex; align-items:center; gap:8px; font-size:0.84rem; font-weight:800; color:#1e3a8a; cursor:pointer; background:#eff6ff; padding:8px 14px; border-radius:999px; border:1px solid #bfdbfe;">
                    <input type="checkbox" id="pa-escopo-global" style="width:16px; height:16px; accent-color:#1d4ed8;">
                    <span>Visão Global (Todos os Setores)</span>
                </label>
            </div>

            <div>
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
                    <span style="font-size:0.84rem; font-weight:800; color:#0f172a;">
                        Botões e Permissões Liberadas (<strong id="pa-contador-perms" style="color:#059669;">0</strong> selecionados)
                    </span>
                    <div style="display:flex; gap:6px;">
                        <button type="button" class="btn btn-outline btn-sm" onclick="marcarTodasPermissoesPA(true)">Marcar Todos</button>
                        <button type="button" class="btn btn-secondary btn-sm" onclick="marcarTodasPermissoesPA(false)">Desmarcar Todos</button>
                    </div>
                </div>

                <div id="pa-grupos-permissoes" style="display:flex; flex-direction:column; gap:12px;"></div>
            </div>

            <div class="modal-actions">
                <button type="button" class="btn btn-secondary" onclick="fecharModalPerfilAcesso()">Cancelar</button>
                <button type="submit" id="btn-salvar-pa" class="btn btn-success">Salvar Perfil</button>
            </div>
        </form>
    </div>
</div>

<div id="modal-editar-cc" class="modal-backdrop" onclick="fecharModalEditarCC()">
    <div class="modal-card modal-md" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div><h3>Editar Centros de Custo</h3><div class="modal-info" id="edit-cc-subtitulo">--</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalEditarCC()">Fechar</button>
        </div>
        <input type="hidden" id="edit-cc-usuario-id">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:10px; flex-wrap:wrap;">
            <span style="font-size:0.82rem; font-weight:700;">Vinculados: <strong id="edit-cc-contador" style="color:var(--funfarme-blue);">0</strong></span>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <input type="text" id="edit-cc-busca" class="input-control" style="padding:6px 10px; font-size:0.8rem;" placeholder="Buscar setor..." oninput="filtrarCheckboxesEditarCC()">
                <button type="button" class="btn btn-secondary btn-sm" onclick="limparCheckboxesEditarCC()">Limpar</button>
            </div>
        </div>
        <div id="edit-cc-checklist" class="cc-checklist modal-body-scroll"></div>
        <div class="modal-actions">
            <button type="button" class="btn btn-secondary" onclick="fecharModalEditarCC()">Cancelar</button>
            <button type="button" class="btn btn-success" id="btn-salvar-edit-cc" onclick="salvarEditarCC()">Salvar Setores</button>
        </div>
    </div>
</div>

<div id="modal-editar-privilegios" class="modal-backdrop" onclick="fecharModalEditarPrivilegios()">
    <div class="modal-card modal-md" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div><h3>Alterar Perfil de Acesso do Usuário</h3><div class="modal-info" id="edit-priv-subtitulo">--</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalEditarPrivilegios()">Fechar</button>
        </div>
        <input type="hidden" id="edit-priv-usuario-id">
        <input type="hidden" id="edit-priv-perfil-id-selecionado">
        <div id="grid-selecao-perfil-usuario" style="display:grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap:10px; max-height:360px; overflow-y:auto; padding:4px;"></div>
        <div class="modal-actions">
            <button type="button" class="btn btn-secondary" onclick="fecharModalEditarPrivilegios()">Cancelar</button>
            <button type="button" class="btn btn-primary" id="btn-salvar-edit-priv" onclick="salvarEditarPrivilegios()">Salvar Perfil</button>
        </div>
    </div>
</div>

<div id="modal-editar-senha" class="modal-backdrop" onclick="fecharModalEditarSenha()">
    <div class="modal-card" style="max-width: 440px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div><h3>Alterar Senha</h3><div class="modal-info" id="edit-senha-subtitulo">--</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalEditarSenha()">Fechar</button>
        </div>
        <form id="form-editar-senha">
            <input type="hidden" id="edit-senha-usuario-id">
            <div class="field-group" style="margin-bottom: 14px;"><label for="edit-nova-senha">Nova Senha *</label><input type="password" id="edit-nova-senha" class="input-control" required minlength="6"></div>
            <div class="field-group"><label for="edit-confirma-senha">Confirmar Nova Senha *</label><input type="password" id="edit-confirma-senha" class="input-control" required minlength="6"></div>
            <div class="modal-actions">
                <button type="button" class="btn btn-secondary" onclick="fecharModalEditarSenha()">Cancelar</button>
                <button type="submit" class="btn btn-success" id="btn-salvar-edit-senha">Salvar Senha</button>
            </div>
        </form>
    </div>
</div>

<script>
    let listaPerfisCache = [];
    let perfisAcessoDetalhadosCache = [];
    let catalogoPermissoesCache = [];
    let usuarioLogadoId = null;

    function _normalizarTextoPerfis(str) {
        return String(str || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _escHtmlGP(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    document.addEventListener("click", (e) => {
        if (!e.target.closest(".perfil-action-menu")) fecharTodosMenusPerfil();
    });
    window.addEventListener("scroll", fecharTodosMenusPerfil, true);
    window.addEventListener("resize", fecharTodosMenusPerfil);

    function alternarSubabaGestaoPerfis(aba) {
        const isUsuarios = aba === "USUARIOS";
        document.getElementById("gp-pane-usuarios").style.display = isUsuarios ? "block" : "none";
        document.getElementById("gp-pane-perfis").style.display = isUsuarios ? "none" : "block";

        const btnU = document.getElementById("btn-tab-gp-usuarios");
        const btnP = document.getElementById("btn-tab-gp-perfis");
        if (btnU) btnU.className = isUsuarios ? "btn btn-primary" : "btn btn-outline";
        if (btnP) btnP.className = !isUsuarios ? "btn btn-primary" : "btn btn-outline";

        if (!isUsuarios) {
            carregarPerfisPersonalizados();
        }
    }

    async function carregarGestores() {
        const tbody = document.getElementById("tbody-gestores");
        if (!tbody) return;

        tbody.innerHTML = typeof window.gerarSkeletonLinhasTabelaHtml === "function"
            ? window.gerarSkeletonLinhasTabelaHtml(6, 5)
            : '<tr><td colspan="6" style="text-align:center; color:#64748b;">Carregando usuários...</td></tr>';

        const btn = document.getElementById("btn-atualizar-perfis");
        if (btn) {
            btn.disabled = true;
            btn.classList.add("is-loading");
            btn.innerText = "Atualizando...";
        }

        try {
            const [resG, resP] = await Promise.all([
                fetch("/api/gestores", { cache: "no-store" }),
                fetch("/api/root/perfis-acesso", { cache: "no-store" })
            ]);
            const data = await resG.json();
            const dataP = await resP.json();

            if (dataP.sucesso) {
                perfisAcessoDetalhadosCache = dataP.perfis || [];
                catalogoPermissoesCache = dataP.catalogo_permissoes || [];
            }

            if (data.sucesso) {
                listaPerfisCache = data.gestores || [];
                usuarioLogadoId = data.usuario_logado_id;
                filtrarTabelaPerfis();
            }
        } finally {
            if (btn) {
                btn.disabled = false;
                btn.classList.remove("is-loading");
                btn.innerText = "Atualizar";
            }
        }
    }

    async function carregarPerfisPersonalizados() {
        const grid = document.getElementById("grid-perfis-personalizados");
        if (!grid) return;

        grid.innerHTML = typeof window.gerarSkeletonCardsHtml === "function"
            ? window.gerarSkeletonCardsHtml(4)
            : '<div style="text-align:center; color:#64748b; padding:24px;">Carregando perfis...</div>';

        try {
            const res = await fetch("/api/root/perfis-acesso", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                grid.innerHTML = `<div style="color:#dc2626; padding:16px;">${_escHtmlGP(d.mensagem)}</div>`;
                return;
            }
            perfisAcessoDetalhadosCache = d.perfis || [];
            catalogoPermissoesCache = d.catalogo_permissoes || [];
            renderizarCardsPerfisPersonalizados();
        } catch (_) {
            grid.innerHTML = '<div style="color:#dc2626; padding:16px;">Erro ao carregar perfis personalizados.</div>';
        }
    }

    function renderizarCardsPerfisPersonalizados() {
        const grid = document.getElementById("grid-perfis-personalizados");
        if (!grid) return;

        const mapaNomesPerms = {};
        catalogoPermissoesCache.forEach(g => {
            (g.itens || []).forEach(it => { mapaNomesPerms[it.codigo] = it.nome; });
        });

        grid.innerHTML = perfisAcessoDetalhadosCache.map(p => {
            const badgeTipo = p.is_superadmin
                ? '<span class="status-pill pill-utilizado">Superadmin</span>'
                : (p.is_sistema
                    ? '<span class="status-pill pill-gestor-badge">Padrão Sistema</span>'
                    : '<span class="status-pill pill-analisada">Personalizado</span>');

            const badgeEscopo = p.escopo_global
                ? '<span style="font-size:0.72rem; font-weight:700; color:#1e40af; background:#eff6ff; border:1px solid #bfdbfe; padding:2px 8px; border-radius:999px;">Todos os Setores</span>'
                : '<span style="font-size:0.72rem; font-weight:700; color:#475569; background:#f1f5f9; border:1px solid #cbd5e1; padding:2px 8px; border-radius:999px;">Por Centro de Custo</span>';

            const chipsPerms = p.is_superadmin
                ? '<span style="font-size:0.76rem; color:#1e40af; font-weight:700;">Acesso irrestrito a todos os botões e configurações.</span>'
                : (p.permissoes || []).map(cod => `
                    <span style="font-size:0.71rem; font-weight:700; color:#0f172a; background:#f8fafc; border:1px solid #cbd5e1; padding:3px 8px; border-radius:8px;">
                        ✓ ${_escHtmlGP(mapaNomesPerms[cod] || cod)}
                    </span>
                `).join("");

            const acoesHtml = p.is_superadmin
                ? '<span style="font-size:0.74rem; color:#64748b; font-style:italic;">Protegido pelo sistema</span>'
                : `
                    <div style="display:flex; gap:6px; flex-wrap:wrap;">
                        <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalCriarOuEditarPerfilAcesso(${p.id})">Editar Botões</button>
                        ${p.is_sistema ? "" : `<button type="button" class="btn btn-danger btn-sm" onclick="excluirPerfilAcesso(${p.id}, '${_escHtmlGP(p.nome)}')">Excluir</button>`}
                    </div>
                `;

            return `
                <div style="background:#ffffff; border:1.5px solid #dbe4f0; border-radius:16px; padding:16px 18px; display:flex; flex-direction:column; justify-content:space-between; gap:12px;">
                    <div>
                        <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:6px;">
                            <strong style="font-size:0.98rem; color:#0f172a;">${_escHtmlGP(p.nome)}</strong>
                            ${badgeTipo}
                        </div>
                        <div style="font-size:0.78rem; color:#64748b; margin-bottom:10px; line-height:1.4;">
                            ${_escHtmlGP(p.descricao || "Sem descrição.")}
                        </div>
                        <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap; margin-bottom:10px;">
                            ${badgeEscopo}
                            <span style="font-size:0.72rem; font-weight:700; color:#059669;">${p.qtd_usuarios} usuário(s)</span>
                        </div>
                        <div style="display:flex; flex-wrap:wrap; gap:5px; max-height:140px; overflow-y:auto;">
                            ${chipsPerms}
                        </div>
                    </div>

                    <div style="padding-top:10px; border-top:1px solid #f1f5f9; display:flex; justify-content:flex-end;">
                        ${acoesHtml}
                    </div>
                </div>
            `;
        }).join("");
    }

    function abrirModalCriarOuEditarPerfilAcesso(perfilId = null) {
        const inpId = document.getElementById("pa-id");
        const inpNome = document.getElementById("pa-nome");
        const inpDesc = document.getElementById("pa-descricao");
        const chkGlobal = document.getElementById("pa-escopo-global");
        const titulo = document.getElementById("modal-pa-titulo");

        let permsMarcadas = new Set();

        if (perfilId) {
            const p = perfisAcessoDetalhadosCache.find(x => x.id === perfilId);
            if (!p || p.is_superadmin) return;
            inpId.value = p.id;
            inpNome.value = p.nome;
            inpNome.disabled = Boolean(p.is_sistema);
            inpDesc.value = p.descricao || "";
            chkGlobal.checked = Boolean(p.escopo_global);
            permsMarcadas = new Set(p.permissoes || []);
            titulo.innerText = `Editar Perfil: ${p.nome}`;
        } else {
            inpId.value = "";
            inpNome.value = "";
            inpNome.disabled = false;
            inpDesc.value = "";
            chkGlobal.checked = false;
            titulo.innerText = "Novo Perfil Personalizado";
        }

        const container = document.getElementById("pa-grupos-permissoes");
        container.innerHTML = catalogoPermissoesCache.map(grp => `
            <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:12px 14px;">
                <div style="font-size:0.75rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1e3a8a; margin-bottom:8px;">
                    ${_escHtmlGP(grp.grupo)}
                </div>
                <div style="display:grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap:8px;">
                    ${(grp.itens || []).map(item => `
                        <label style="display:flex; align-items:flex-start; gap:9px; background:#ffffff; border:1px solid #cbd5e1; border-radius:10px; padding:9px 11px; cursor:pointer;">
                            <input type="checkbox" name="pa_perm_check" value="${_escHtmlGP(item.codigo)}" ${permsMarcadas.has(item.codigo) ? "checked" : ""} onchange="atualizarContadorPermissoesPA()" style="margin-top:2px; width:16px; height:16px; accent-color:#059669;">
                            <div>
                                <div style="font-size:0.81rem; font-weight:800; color:#0f172a;">${_escHtmlGP(item.nome)}</div>
                                <div style="font-size:0.72rem; color:#64748b; line-height:1.35; margin-top:2px;">${_escHtmlGP(item.descricao)}</div>
                            </div>
                        </label>
                    `).join("")}
                </div>
            </div>
        `).join("");

        atualizarContadorPermissoesPA();
        document.getElementById("modal-crud-perfil-acesso").style.display = "flex";
    }

    function fecharModalPerfilAcesso() {
        document.getElementById("modal-crud-perfil-acesso").style.display = "none";
    }

    function marcarTodasPermissoesPA(marcar) {
        document.querySelectorAll('input[name="pa_perm_check"]').forEach(cb => { cb.checked = marcar; });
        atualizarContadorPermissoesPA();
    }

    function atualizarContadorPermissoesPA() {
        const total = document.querySelectorAll('input[name="pa_perm_check"]:checked').length;
        const el = document.getElementById("pa-contador-perms");
        if (el) el.innerText = total;
    }

    async function salvarPerfilAcesso(e) {
        e.preventDefault();
        const id = document.getElementById("pa-id").value;
        const nome = document.getElementById("pa-nome").value.trim();
        const descricao = document.getElementById("pa-descricao").value.trim();
        const escopo_global = document.getElementById("pa-escopo-global").checked;
        const permissoes = Array.from(document.querySelectorAll('input[name="pa_perm_check"]:checked')).map(cb => cb.value);

        if (!permissoes.length) {
            mostrarToast("Marque pelo menos um botão/permissão para este perfil.", true);
            return;
        }

        const btn = document.getElementById("btn-salvar-pa");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const url = id ? `/api/root/perfis-acesso/${id}` : "/api/root/perfis-acesso";
            const method = id ? "PUT" : "POST";
            const res = await fetch(url, {
                method,
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nome, descricao, escopo_global, permissoes }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalPerfilAcesso();
                await carregarPerfisPersonalizados();
                await carregarGestores();
            }
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Perfil";
        }
    }

    function excluirPerfilAcesso(perfilId, nome) {
        abrirModalConfirmacao({
            titulo: "Excluir Perfil Personalizado",
            mensagem: `Deseja excluir permanentemente o perfil <strong>${nome}</strong>?`,
            textoBotao: "Sim, Excluir",
            onConfirm: async () => {
                const res = await fetch(`/api/root/perfis-acesso/${perfilId}`, { method: "DELETE" });
                const d = await res.json();
                mostrarToast(d.mensagem, !d.sucesso);
                if (d.sucesso) {
                    await carregarPerfisPersonalizados();
                    await carregarGestores();
                }
            }
        });
    }

    function filtrarTabelaPerfis() {
        const termo = _normalizarTextoPerfis(document.getElementById("filtro-perfis")?.value);
        renderizarTabelaPerfis(listaPerfisCache.filter(g =>
            _normalizarTextoPerfis(g.cracha).includes(termo) ||
            _normalizarTextoPerfis(g.nome).includes(termo) ||
            _normalizarTextoPerfis(g.perfil_nome || g.role).includes(termo) ||
            _normalizarTextoPerfis(g.centros_custo.join(" ")).includes(termo)
        ));
    }

    function fecharTodosMenusPerfil() {
        document.querySelectorAll(".perfil-dropdown.open").forEach(el => el.classList.remove("open"));
    }

    function toggleMenuPerfil(event, idUsuario) {
        event.stopPropagation();
        const botao = event.currentTarget;
        const alvo = document.getElementById(`menu-perfil-${idUsuario}`);
        const estavaAberto = alvo.classList.contains("open");
        fecharTodosMenusPerfil();
        if (estavaAberto) return;
        alvo.classList.add("open");
        const rect = botao.getBoundingClientRect();
        const menuWidth = Math.max(alvo.offsetWidth || 225, 225);
        const menuHeight = alvo.offsetHeight || 175;
        let left = Math.min(Math.max(12, rect.right - menuWidth), window.innerWidth - menuWidth - 12);
        let top = rect.bottom + 6;
        if (top + menuHeight > window.innerHeight - 12) top = Math.max(12, rect.top - menuHeight - 6);
        alvo.style.left = `${left}px`;
        alvo.style.top = `${top}px`;
    }

    function renderizarTabelaPerfis(lista) {
        const tbody = document.getElementById("tbody-gestores");
        if (!lista.length) {
            tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">Nenhum usuário encontrado.</td></tr>';
            return;
        }
        tbody.innerHTML = lista.map(g => {
            const isSuper = Boolean(g.is_superadmin || g.role === "ROOT");
            const isSelf = g.id === usuarioLogadoId;
            const roleBadge = isSuper
                ? `<span class="status-pill pill-utilizado">${_escHtmlGP(g.perfil_nome || "ROOT")}</span>`
                : `<span class="status-pill pill-gestor-badge">${_escHtmlGP(g.perfil_nome || g.role)}</span>`;
            const statusBadge = g.ativo
                ? '<span class="status-pill pill-analisada">Ativo</span>'
                : '<span class="status-pill pill-expirado">Bloqueado</span>';

            let ccsTxt = "";
            if (isSuper) {
                ccsTxt = '<span style="color:#1e40af; font-weight:700; font-size:0.78rem;">Acesso Global Irrestrito</span>';
            } else if (g.escopo_global) {
                ccsTxt = '<span style="color:#059669; font-weight:700; font-size:0.78rem;">Visão Global (Todos Setores)</span>';
            } else {
                ccsTxt = g.centros_custo.length ? _escHtmlGP(g.centros_custo.join(", ")) : '<span style="color:#94a3b8;">Nenhum vinculado</span>';
            }

            const bloquearItem = isSelf
                ? ""
                : `<button type="button" class="dropdown-item ${g.ativo ? "item-danger" : "item-success"}" onclick="fecharTodosMenusPerfil(); alternarGestor(${g.id})">${g.ativo ? "Bloquear Acesso" : "Ativar Acesso"}</button>`;

            return `
                <tr>
                    <td><strong>${_escHtmlGP(g.cracha)}</strong></td>
                    <td>${_escHtmlGP(g.nome)}</td>
                    <td>${roleBadge}</td>
                    <td>${ccsTxt}</td>
                    <td>${statusBadge}</td>
                    <td style="text-align:right;">
                        <div class="perfil-action-menu">
                            <button type="button" class="btn-gerenciar-perfil" onclick="toggleMenuPerfil(event, ${g.id})"><span>Gerenciar</span> ▾</button>
                            <div id="menu-perfil-${g.id}" class="perfil-dropdown">
                                ${isSuper ? "" : `<button type="button" class="dropdown-item" onclick="fecharTodosMenusPerfil(); abrirModalEditarCC(${g.id})">Editar Centros de Custo</button>`}
                                <button type="button" class="dropdown-item" onclick="fecharTodosMenusPerfil(); abrirModalEditarPrivilegios(${g.id})" ${isSelf ? "disabled" : ""}>Alterar Perfil de Acesso</button>
                                <button type="button" class="dropdown-item" onclick="fecharTodosMenusPerfil(); abrirModalEditarSenha(${g.id})">Alterar Senha</button>
                                ${bloquearItem}
                            </div>
                        </div>
                    </td>
                </tr>
            `;
        }).join("");
    }

    async function abrirModalEditarCC(id) {
        const u = listaPerfisCache.find(x => x.id === id);
        if (!u) return;
        document.getElementById("edit-cc-usuario-id").value = u.id;
        document.getElementById("edit-cc-subtitulo").innerText = `${u.cracha} — ${u.nome}`;
        document.getElementById("edit-cc-busca").value = "";
        const ccs = await garantirCCsCarregados();
        const vinculadosSet = new Set(u.centros_custo_ids || []);
        const box = document.getElementById("edit-cc-checklist");
        box.innerHTML = ccs.map(cc => {
            const checked = vinculadosSet.has(cc.id) ? "checked" : "";
            return `<label class="cc-item" data-texto="${_normalizarTextoPerfis(`${cc.codigo_cc} ${cc.nome}`)}"><input type="checkbox" name="edit_ccs_selecionados" value="${cc.id}" ${checked} onchange="atualizarContadorEditarCC()"><span><strong>${cc.codigo_cc}</strong> - ${cc.nome}</span></label>`;
        }).join("");
        atualizarContadorEditarCC();
        document.getElementById("modal-editar-cc").style.display = "flex";
    }

    function fecharModalEditarCC() { document.getElementById("modal-editar-cc").style.display = "none"; }
    function atualizarContadorEditarCC() {
        const lbl = document.getElementById("edit-cc-contador");
        if (lbl) lbl.innerText = document.querySelectorAll('input[name="edit_ccs_selecionados"]:checked').length;
    }
    function filtrarCheckboxesEditarCC() {
        const t = _normalizarTextoPerfis(document.getElementById("edit-cc-busca").value);
        document.querySelectorAll("#edit-cc-checklist .cc-item").forEach(el => {
            el.style.display = el.dataset.texto.includes(t) ? "flex" : "none";
        });
    }
    function limparCheckboxesEditarCC() {
        document.querySelectorAll('input[name="edit_ccs_selecionados"]').forEach(cb => cb.checked = false);
        atualizarContadorEditarCC();
    }

    async function salvarEditarCC() {
        const id = document.getElementById("edit-cc-usuario-id").value;
        const ccsIds = Array.from(document.querySelectorAll('input[name="edit_ccs_selecionados"]:checked')).map(cb => parseInt(cb.value, 10));
        const btn = document.getElementById("btn-salvar-edit-cc");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";
        try {
            const res = await fetch(`/api/gestores/${id}/centros-custo`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ centros_custo_ids: ccsIds })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalEditarCC();
                carregarGestores();
            }
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Setores";
        }
    }

    function abrirModalEditarPrivilegios(id) {
        const u = listaPerfisCache.find(x => x.id === id);
        if (!u) return;
        document.getElementById("edit-priv-usuario-id").value = u.id;
        document.getElementById("edit-priv-subtitulo").innerText = `${u.cracha} — ${u.nome}`;

        const grid = document.getElementById("grid-selecao-perfil-usuario");
        grid.innerHTML = perfisAcessoDetalhadosCache.map(p => `
            <div class="role-option-card" id="card-perfil-opt-${p.id}" tabindex="0" role="button" onclick="selecionarPerfilUsuarioCard(${p.id})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();selecionarPerfilUsuarioCard(${p.id});}">
                <div class="role-option-title">
                    <span>${_escHtmlGP(p.nome)}</span>
                    <span class="status-pill ${p.is_superadmin ? "pill-utilizado" : "pill-gestor-badge"}">${p.is_superadmin ? "Admin" : `${(p.permissoes || []).length} botões`}</span>
                </div>
                <p class="role-option-desc">${_escHtmlGP(p.descricao || (p.escopo_global ? "Visão global de todos os setores." : "Restrito aos Centros de Custo vinculados."))}</p>
            </div>
        `).join("");

        const inicialId = u.perfil_id || (perfisAcessoDetalhadosCache.find(p => p.codigo === u.role)?.id) || "";
        selecionarPerfilUsuarioCard(inicialId);
        document.getElementById("modal-editar-privilegios").style.display = "flex";
    }

    function fecharModalEditarPrivilegios() { document.getElementById("modal-editar-privilegios").style.display = "none"; }

    function selecionarPerfilUsuarioCard(perfilId) {
        document.getElementById("edit-priv-perfil-id-selecionado").value = perfilId;
        document.querySelectorAll("#grid-selecao-perfil-usuario .role-option-card").forEach(el => {
            el.classList.toggle("selected", el.id === `card-perfil-opt-${perfilId}`);
        });
    }

    async function salvarEditarPrivilegios() {
        const id = document.getElementById("edit-priv-usuario-id").value;
        const perfil_id = document.getElementById("edit-priv-perfil-id-selecionado").value;
        if (!perfil_id) {
            mostrarToast("Selecione um perfil de acesso.", true);
            return;
        }
        const btn = document.getElementById("btn-salvar-edit-priv");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";
        try {
            const res = await fetch(`/api/gestores/${id}/privilegios`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ perfil_id: parseInt(perfil_id, 10) })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalEditarPrivilegios();
                carregarGestores();
                carregarMetricasRoot();
            }
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Perfil";
        }
    }

    function abrirModalEditarSenha(id) {
        const u = listaPerfisCache.find(x => x.id === id);
        if (!u) return;
        document.getElementById("form-editar-senha").reset();
        document.getElementById("edit-senha-usuario-id").value = u.id;
        document.getElementById("edit-senha-subtitulo").innerText = `${u.cracha} — ${u.nome}`;
        document.getElementById("modal-editar-senha").style.display = "flex";
        setTimeout(() => document.getElementById("edit-nova-senha")?.focus(), 60);
    }

    function fecharModalEditarSenha() { document.getElementById("modal-editar-senha").style.display = "none"; }

    document.getElementById("form-editar-senha")?.addEventListener("submit", async (e) => {
        e.preventDefault();
        const id = document.getElementById("edit-senha-usuario-id").value;
        const nova_senha = document.getElementById("edit-nova-senha").value;
        if (nova_senha !== document.getElementById("edit-confirma-senha").value) {
            mostrarToast("As senhas não conferem.", true);
            return;
        }
        const btn = document.getElementById("btn-salvar-edit-senha");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";
        try {
            const res = await fetch(`/api/gestores/${id}/senha`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nova_senha })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) fecharModalEditarSenha();
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Senha";
        }
    });

    async function alternarGestor(id) {
        const res = await fetch(`/api/gestores/${id}/alternar-status`, { method: "PUT" });
        const d = await res.json();
        mostrarToast(d.mensagem, !d.sucesso);
        if (d.sucesso) {
            carregarGestores();
            carregarMetricasRoot();
        }
    }
</script>
```

### Arquivo: `app/views/html/historico_ocorrencias.html`
```html
{% if tem_perm('historico_ocorrencias') %}
<section id="aba-historico-ocorrencias" class="tab-content">
    <div class="hist-ocorr-panel">
        <div class="hist-ocorr-header">
            <div class="hist-ocorr-title-wrap">
                <div class="hist-ocorr-title-icon" aria-hidden="true">
                    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="3" y="3" width="7" height="7" rx="1.5"></rect>
                        <rect x="14" y="3" width="7" height="7" rx="1.5"></rect>
                        <rect x="14" y="14" width="7" height="7" rx="1.5"></rect>
                        <rect x="3" y="14" width="7" height="7" rx="1.5"></rect>
                    </svg>
                </div>
                <div>
                    <h2 class="hist-ocorr-title">Histórico de Ocorrência</h2>
                    <div class="hist-ocorr-subtitle">
                        Registros acumulados por data — Ocorrências Assistenciais, Administrativas e CCs Não Mapeados (Fora HCM/HB)
                    </div>
                </div>
            </div>

            <div class="hist-ocorr-filters">
                {% if tem_perm('ocorrencia_cc_externo') %}
                <button type="button" class="btn btn-primary btn-sm" onclick="abrirModalRegistroOcorrenciaRoot()">
                    + Nova Ocorrência (CC Não HCM/HB)
                </button>
                {% endif %}
                <select id="hist-ocorr-categoria" class="select-control" onchange="filtrarHistoricoOcorrenciasMapa()">
                    <option value="TODOS" selected>Todas ocorrências</option>
                    <option value="ASSISTENCIAL">Ocorrência Assistencial</option>
                    <option value="ADMINISTRATIVA">Ocorrência Administrativa</option>
                </select>
                <input
                    type="text"
                    id="hist-ocorr-busca"
                    class="input-control"
                    style="width: 240px;"
                    placeholder="Buscar data, setor, relato ou autor..."
                    oninput="filtrarHistoricoOcorrenciasMapa()"
                >
                <button type="button" id="btn-hist-ocorr-atualizar" class="btn btn-outline btn-sm" onclick="carregarHistoricoOcorrenciasMapa()">
                    Atualizar
                </button>
            </div>
        </div>

        <div class="hist-ocorr-bento-summary" aria-label="Resumo das ocorrências">
            <button type="button" id="hist-kpi-btn-todos" class="hist-ocorr-kpi-tile is-active" onclick="selecionarCategoriaHistoricoOcorr('TODOS')">
                <div>
                    <div class="hist-ocorr-kpi-label">Total de Registros</div>
                    <div class="hist-ocorr-kpi-value" id="hist-ocorr-kpi-total">0</div>
                </div>
                <div class="hist-ocorr-kpi-badge" aria-hidden="true">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg>
                </div>
            </button>

            <button type="button" id="hist-kpi-btn-assist" class="hist-ocorr-kpi-tile kpi-assist" onclick="selecionarCategoriaHistoricoOcorr('ASSISTENCIAL')">
                <div>
                    <div class="hist-ocorr-kpi-label">Assistenciais / Apoio</div>
                    <div class="hist-ocorr-kpi-value" id="hist-ocorr-kpi-assist">0</div>
                </div>
                <div class="hist-ocorr-kpi-badge" aria-hidden="true">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"></path></svg>
                </div>
            </button>

            <button type="button" id="hist-kpi-btn-adm" class="hist-ocorr-kpi-tile kpi-adm" onclick="selecionarCategoriaHistoricoOcorr('ADMINISTRATIVA')">
                <div>
                    <div class="hist-ocorr-kpi-label">Administrativas</div>
                    <div class="hist-ocorr-kpi-value" id="hist-ocorr-kpi-adm">0</div>
                </div>
                <div class="hist-ocorr-kpi-badge" aria-hidden="true">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="2" y="7" width="20" height="14" rx="2"></rect><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"></path></svg>
                </div>
            </button>
        </div>

        <div class="hist-ocorr-bento-toolbar">
            <span id="hist-ocorr-resumo-exibicao">Clique em uma data para expandir os registros em Bento Grid.</span>
            <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                <button type="button" class="btn btn-outline btn-sm" onclick="expandirTodasPastasOcorr()">Expandir todas</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="recolherTodasPastasOcorr()">Recolher todas</button>
            </div>
        </div>

        <div id="grid-historico-ocorrencias-bento">
            <div class="hist-ocorr-folders">
                <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-line" style="width:75%;"></div></div>
                <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-line" style="width:75%;"></div></div>
                <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-line" style="width:75%;"></div></div>
            </div>
        </div>
    </div>
</section>

<script>
    let _histOcorrListaCache = [];
    let _histOcorrPastasAbertas = new Set();
    let _histOcorrPrimeiraCarga = true;

    function _escHistOcorr(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _escJsHistOcorr(texto) {
        return String(texto ?? "")
            .replace(/\\/g, "\\\\")
            .replace(/'/g, "\\'")
            .replace(/"/g, "&quot;");
    }

    function _normalizarBuscaHistOcorr(texto) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(texto);
        }
        return String(texto ?? "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function abrirHistoricoOcorrenciasMapa(btn) {
        const secao = document.getElementById("aba-historico-ocorrencias");
        if (!secao) return;

        if (typeof fecharTodosMenusPerfil === "function") fecharTodosMenusPerfil();
        if (typeof fecharSubmenuProgramacao === "function") fecharSubmenuProgramacao();

        document.querySelectorAll(".tab-content").forEach(el => el.classList.remove("active"));
        document.querySelectorAll(".glass-nav-btn").forEach(el => el.classList.remove("active"));
        secao.classList.add("active");

        const btnAlvo = btn || document.getElementById("btn-menu-historico-ocorrencias");
        if (btnAlvo) btnAlvo.classList.add("active");

        const kpiGrid = document.getElementById("kpi-grid");
        if (kpiGrid) kpiGrid.style.display = "none";

        if (window.innerWidth <= 920) {
            document.getElementById("sidebar")?.classList.remove("open");
            document.getElementById("sidebar-overlay")?.classList.remove("open");
            document.getElementById("btn-menu-mobile")?.setAttribute("aria-expanded", "false");
        }

        carregarHistoricoOcorrenciasMapa();
    }

    function selecionarCategoriaHistoricoOcorr(categoria) {
        const sel = document.getElementById("hist-ocorr-categoria");
        if (sel) sel.value = categoria;
        filtrarHistoricoOcorrenciasMapa();
    }

    function _atualizarKpisHistoricoOcorr() {
        const total = _histOcorrListaCache.length;
        const assist = _histOcorrListaCache.filter(i => i.categoria_ocorrencia === "ASSISTENCIAL").length;
        const adm = total - assist;

        const elTotal = document.getElementById("hist-ocorr-kpi-total");
        const elAssist = document.getElementById("hist-ocorr-kpi-assist");
        const elAdm = document.getElementById("hist-ocorr-kpi-adm");
        if (elTotal) elTotal.innerText = total;
        if (elAssist) elAssist.innerText = assist;
        if (elAdm) elAdm.innerText = adm;

        const catAtual = document.getElementById("hist-ocorr-categoria")?.value || "TODOS";
        document.getElementById("hist-kpi-btn-todos")?.classList.toggle("is-active", catAtual === "TODOS");
        document.getElementById("hist-kpi-btn-assist")?.classList.toggle("is-active", catAtual === "ASSISTENCIAL");
        document.getElementById("hist-kpi-btn-adm")?.classList.toggle("is-active", catAtual === "ADMINISTRATIVA");
    }

    async function carregarHistoricoOcorrenciasMapa() {
        const grid = document.getElementById("grid-historico-ocorrencias-bento");
        const btnAtualizar = document.getElementById("btn-hist-ocorr-atualizar");
        if (!grid) return;

        if (btnAtualizar) {
            btnAtualizar.disabled = true;
            btnAtualizar.classList.add("is-loading");
            btnAtualizar.innerText = "Atualizando...";
        }
        grid.innerHTML = `<div class="hist-ocorr-folders">${typeof window.gerarSkeletonCardsHtml === "function" ? window.gerarSkeletonCardsHtml(6) : '<div class="hist-ocorr-loading">Carregando histórico de ocorrências...</div>'}</div>`;

        try {
            const res = await fetch("/api/root/historico-ocorrencias", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                grid.innerHTML = `
                    <div class="hist-ocorr-error">
                        <span>${_escHistOcorr(d.mensagem || "Não foi possível carregar o histórico.")}</span>
                        <button type="button" class="btn btn-outline btn-sm" onclick="carregarHistoricoOcorrenciasMapa()">Tentar novamente</button>
                    </div>
                `;
                return;
            }
            _histOcorrListaCache = Array.isArray(d.ocorrencias) ? d.ocorrencias : [];
            _atualizarKpisHistoricoOcorr();
            filtrarHistoricoOcorrenciasMapa();
        } catch (err) {
            grid.innerHTML = `
                <div class="hist-ocorr-error">
                    <span>Erro de conexão ao carregar o histórico de ocorrências.</span>
                    <button type="button" class="btn btn-outline btn-sm" onclick="carregarHistoricoOcorrenciasMapa()">Tentar novamente</button>
                </div>
            `;
        } finally {
            if (btnAtualizar) {
                btnAtualizar.disabled = false;
                btnAtualizar.classList.remove("is-loading");
                btnAtualizar.innerText = "Atualizar";
            }
        }
    }

    function togglePastaDataOcorr(dataChave) {
        if (_histOcorrPastasAbertas.has(dataChave)) {
            _histOcorrPastasAbertas.delete(dataChave);
        } else {
            _histOcorrPastasAbertas.add(dataChave);
        }
        filtrarHistoricoOcorrenciasMapa();
    }

    function expandirTodasPastasOcorr() {
        _histOcorrListaCache.forEach(item => {
            const chave = item.data_iso || item.data_br;
            if (chave) _histOcorrPastasAbertas.add(chave);
        });
        filtrarHistoricoOcorrenciasMapa();
    }

    function recolherTodasPastasOcorr() {
        _histOcorrPastasAbertas.clear();
        filtrarHistoricoOcorrenciasMapa();
    }

    function filtrarHistoricoOcorrenciasMapa() {
        _atualizarKpisHistoricoOcorr();

        const catFiltro = document.getElementById("hist-ocorr-categoria")?.value || "TODOS";
        const termo = _normalizarBuscaHistOcorr(document.getElementById("hist-ocorr-busca")?.value || "");

        const filtrada = _histOcorrListaCache.filter(item => {
            if (catFiltro !== "TODOS" && item.categoria_ocorrencia !== catFiltro) return false;
            if (!termo) return true;
            const alvo = _normalizarBuscaHistOcorr([
                item.data_br,
                item.turno,
                item.nome_unidade,
                item.categoria_label,
                item.resumo_completo,
                item.registrado_por,
                ...(Array.isArray(item.ocorrencias_lista) ? item.ocorrencias_lista : [])
            ].join(" "));
            return alvo.includes(termo);
        });

        renderizarHistoricoOcorrenciasBento(filtrada, Boolean(termo || catFiltro !== "TODOS"));
    }

    function renderizarHistoricoOcorrenciasBento(lista, temFiltro = false) {
        const grid = document.getElementById("grid-historico-ocorrencias-bento");
        const elResumo = document.getElementById("hist-ocorr-resumo-exibicao");
        if (!grid) return;

        if (!lista.length) {
            if (elResumo) elResumo.innerText = "Nenhum registro encontrado com os filtros atuais.";
            grid.innerHTML = '<div class="hist-ocorr-empty">Nenhuma ocorrência encontrada.</div>';
            return;
        }

        const grupos = new Map();
        lista.forEach(item => {
            const chave = item.data_iso || item.data_br;
            if (!grupos.has(chave)) {
                grupos.set(chave, {
                    data_chave: chave,
                    data_br: item.data_br,
                    itens: [],
                });
            }
            grupos.get(chave).itens.push(item);
        });

        const pastas = Array.from(grupos.values());
        if (_histOcorrPrimeiraCarga && pastas.length > 0) {
            _histOcorrPastasAbertas.add(pastas[0].data_chave);
            _histOcorrPrimeiraCarga = false;
        }

        if (elResumo) {
            elResumo.innerText = `Exibindo ${lista.length} ${lista.length === 1 ? "registro" : "registros"} em ${pastas.length} ${pastas.length === 1 ? "data" : "datas"}.`;
        }

        grid.innerHTML = `
            <div class="hist-ocorr-folders">
                ${pastas.map(pasta => {
                    const aberta = temFiltro || _histOcorrPastasAbertas.has(pasta.data_chave);
                    const qtdAssist = pasta.itens.filter(i => i.categoria_ocorrencia === "ASSISTENCIAL").length;
                    const qtdAdm = pasta.itens.filter(i => i.categoria_ocorrencia !== "ASSISTENCIAL").length;

                    const cardsHtml = pasta.itens.map(item => {
                        const isAssist = item.categoria_ocorrencia === "ASSISTENCIAL";
                        const isNoturno = String(item.turno || "").toUpperCase() === "NOTURNO";
                        const relatoTexto = String(item.resumo_completo || "");
                        const cardLargo = relatoTexto.length > 140 && pasta.itens.length > 1;
                        const subtags = Array.isArray(item.ocorrencias_lista)
                            ? item.ocorrencias_lista
                                .filter(t => t && t !== item.categoria_label)
                                .map(t => `<span class="hist-ocorr-subtag">${_escHistOcorr(t)}</span>`)
                                .join("")
                            : "";

                        return `
                            <article class="hist-ocorr-card ${isAssist ? "is-assistencial" : "is-administrativa"} ${cardLargo ? "is-wide" : ""}">
                                <div class="hist-ocorr-card-top">
                                    <span class="hist-ocorr-card-date">${_escHistOcorr(item.data_br)}</span>
                                    <span class="hist-ocorr-turno ${isNoturno ? "is-noturno" : "is-diurno"}">${_escHistOcorr(item.turno || "DIURNO")}</span>
                                </div>
                                <div class="hist-ocorr-unidade">${_escHistOcorr(item.nome_unidade)}</div>
                                <div class="hist-ocorr-tags-row">
                                    <span class="status-pill ${isAssist ? "pill-analisada" : "pill-utilizado"}">
                                        ${_escHistOcorr(item.categoria_label)}
                                    </span>
                                    ${subtags}
                                </div>
                                <div class="hist-ocorr-relato">${_escHistOcorr(relatoTexto || "--")}</div>
                                <div class="hist-ocorr-autor">
                                    <span>Por <strong>${_escHistOcorr(item.registrado_por)}</strong></span>
                                    <span>${_escHistOcorr(item.atualizado_em)}</span>
                                </div>
                            </article>
                        `;
                    }).join("");

                    return `
                        <div class="hist-ocorr-folder ${aberta ? "is-open" : ""}">
                            <button
                                type="button"
                                class="hist-ocorr-folder-header"
                                aria-expanded="${aberta ? "true" : "false"}"
                                onclick="togglePastaDataOcorr('${_escJsHistOcorr(pasta.data_chave)}')"
                            >
                                <div class="hist-ocorr-folder-left">
                                    <span class="hist-ocorr-date-chip">${_escHistOcorr(pasta.data_br)}</span>
                                    <div>
                                        <div class="hist-ocorr-folder-title">Ocorrências de ${_escHistOcorr(pasta.data_br)}</div>
                                        <div class="hist-ocorr-folder-meta">${qtdAssist} Assistencial/Apoio • ${qtdAdm} Administrativa</div>
                                    </div>
                                </div>
                                <div class="hist-ocorr-folder-right">
                                    <span class="hist-ocorr-count-pill">${pasta.itens.length} ${pasta.itens.length === 1 ? "registro" : "registros"}</span>
                                    <svg class="hist-ocorr-chevron" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4">
                                        <polyline points="6 9 12 15 18 9"></polyline>
                                    </svg>
                                </div>
                            </button>
                            ${aberta ? `
                                <div class="hist-ocorr-folder-content">
                                    <div class="hist-ocorr-grid">${cardsHtml}</div>
                                </div>
                            ` : ""}
                        </div>
                    `;
                }).join("")}
            </div>
        `;
    }
</script>
{% endif %}
```

### Arquivo: `app/views/html/index.html`
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análise de Hora Extra | FUNFARME</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/analise_he.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/visao_global.css') }}">
    {% if tem_alguma_perm('prog_gerar_relatorio', 'prog_consultar_relatorios') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/programacao_assistencial.css') }}">
    {% endif %}
    {% if tem_alguma_perm('mapa_integrada', 'mapa_executivo') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/mapa_assistencial.css') }}">
    {% endif %}
    {% if tem_perm('historico_ocorrencias') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/historico_ocorrencias.css') }}?v=2">
    {% endif %}
    {% if tem_perm('convites_acesso') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/convite.css') }}">
    {% endif %}
    {% if tem_perm('gestao_perfis') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/gestao_perfis.css') }}">
    {% endif %}
    {% if tem_perm('integracao_senior') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/integracao_senior.css') }}">
    {% endif %}
    {% if tem_perm('dashboard_powerbi') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/dashboard_powerbi.css') }}">
    {% endif %}
    {% if tem_perm('solicitacoes_he_aprovar') %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/solicitacoes_he.css') }}">
    {% endif %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/responsive_ui.css') }}">
    <style>
        .kpi-grid-root {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(430px, 1fr));
            gap: 16px;
            margin-bottom: 18px;
        }
        .kpi-grid-gestor {
            display: grid;
            grid-template-columns: 1fr;
            gap: 16px;
            margin-bottom: 18px;
        }
        .nav-badge-count {
            margin-left: auto;
            padding: 2px 8px;
            border-radius: 999px;
            background: #ef4444;
            color: #ffffff;
            font-size: 0.7rem;
            font-weight: 800;
            line-height: 1.2;
            box-shadow: 0 2px 6px rgba(239, 68, 68, 0.35);
            font-variant-numeric: tabular-nums;
        }
        .mp-pass-wrap {
            position: relative;
            display: flex;
            align-items: center;
        }
        .mp-pass-wrap .input-control {
            width: 100%;
            padding-right: 40px;
        }
        .mp-pass-toggle {
            position: absolute;
            right: 8px;
            width: 30px;
            height: 30px;
            border: none;
            background: transparent;
            color: #64748b;
            border-radius: 7px;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            transition: background-color 0.15s ease, color 0.15s ease;
        }
        .mp-pass-toggle:hover {
            background: #f1f5f9;
            color: #1e3a8a;
        }
        .mp-senha-rules {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            padding: 8px 11px;
            border-radius: 10px;
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            font-size: 0.75rem;
            font-weight: 600;
            color: #64748b;
        }
        .mp-rule-item {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            transition: color 0.15s ease;
        }
        .mp-rule-item.is-valid {
            color: #059669;
            font-weight: 700;
        }
    </style>
</head>
<body
    data-perfil="{{ perfil or '' }}"
    data-permissoes='{{ ((g.permissoes | list) if (g is defined and g.permissoes is defined and g.permissoes) else []) | tojson }}'
    data-escopo-global="{{ '1' if (escopo_global_ativo is defined and escopo_global_ativo()) else '0' }}"
    data-superadmin="{{ '1' if (g is defined and g.is_superadmin is defined and g.is_superadmin) else '0' }}"
>

    <div id="sidebar-overlay" class="sidebar-overlay" onclick="toggleSidebarMobile()"></div>

    <aside id="sidebar" class="sidebar" aria-label="Navegação principal">
        <div class="sidebar-top">
            <div class="brand-box">
                <img src="/logo-funfarme" alt="FUNFARME">
                <div class="brand-title">Análise de Hora Extra</div>
            </div>

            <div>
                <div class="nav-section-label">Menu</div>
                <nav class="glass-menu" id="sidebar-nav-menu">
                    {% if tem_alguma_perm('faltas_visao_global', 'faltas_analisar') %}
                    <button type="button" id="btn-nav-aba-faltas" class="glass-nav-btn" data-tab="aba-faltas" onclick="trocarAba('aba-faltas', this)">
                        <span class="nav-icon-wrap">
                            {% if tem_perm('faltas_visao_global') %}
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1.5"></rect><rect x="14" y="3" width="7" height="7" rx="1.5"></rect><rect x="14" y="14" width="7" height="7" rx="1.5"></rect><rect x="3" y="14" width="7" height="7" rx="1.5"></rect></svg>
                            {% else %}
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                <circle cx="8.5" cy="7" r="4"></circle>
                                <line x1="18" y1="8" x2="23" y2="13"></line>
                                <line x1="23" y1="8" x2="18" y2="13"></line>
                            </svg>
                            {% endif %}
                        </span>
                        <span>{{ 'Visão Global' if tem_perm('faltas_visao_global') else 'Análise de Faltas' }}</span>
                    </button>
                    {% endif %}

                    {% if tem_alguma_perm('prog_gerar_relatorio', 'prog_consultar_relatorios') %}
                    <div class="nav-group-prog">
                        <button type="button" id="btn-menu-prog-pai" class="glass-nav-btn" data-tab="aba-programacao" aria-expanded="false" onclick="toggleSubmenuProgramacao(this)">
                            <span class="nav-icon-wrap">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"></path>
                                    <rect x="9" y="3" width="6" height="4" rx="1"></rect>
                                    <path d="M9 14l2 2 4-4"></path>
                                </svg>
                            </span>
                            <span style="flex:1; text-align:left;">Programação Assistencial</span>
                            <span id="badge-nav-prog-pai" class="nav-badge-count" style="display:none; margin-right:6px;">0</span>
                            <svg id="chevron-prog" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" style="transition: transform 0.2s;">
                                <polyline points="6 9 12 15 18 9"></polyline>
                            </svg>
                        </button>

                        <div id="submenu-programacao" class="glass-submenu" style="display: none; padding-left: 16px; margin-top: 6px; flex-direction: column; gap: 5px;">
                            {% if tem_perm('prog_gerar_relatorio') %}
                            <button type="button" id="btn-sub-gerar-relatorio" class="glass-nav-btn glass-sub-btn" onclick="abrirGerarRelatorioProgramacao(this)">
                                <span class="nav-icon-wrap" style="width:24px; height:24px;">
                                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4">
                                        <line x1="12" y1="5" x2="12" y2="19"></line>
                                        <line x1="5" y1="12" x2="19" y2="12"></line>
                                    </svg>
                                </span>
                                <span>Gerar Relatório</span>
                            </button>
                            {% endif %}

                            {% if tem_perm('prog_consultar_relatorios') %}
                            <button type="button" id="btn-sub-consultar-relatorios" class="glass-nav-btn glass-sub-btn" onclick="abrirConsultarRelatoriosProgramacao(this)">
                                <span class="nav-icon-wrap" style="width:24px; height:24px;">
                                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                                        <circle cx="11" cy="11" r="8"></circle>
                                        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                                    </svg>
                                </span>
                                <span style="flex:1; text-align:left;">Consultar Relatórios</span>
                                <span id="badge-nav-prog-consultar" class="nav-badge-count" style="display:none;">0</span>
                            </button>
                            {% endif %}
                        </div>
                    </div>
                    {% endif %}

                    {% if tem_perm('mapa_integrada') %}
                    <button type="button" class="glass-nav-btn" data-tab="aba-mapa-assistencial" onclick="abrirModoMapaAssistencial('INTEGRADA', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="4" y="2" width="16" height="20" rx="2" ry="2"></rect>
                                <path d="M9 22v-4h6v4"></path>
                                <path d="M8 6h.01"></path><path d="M16 6h.01"></path><path d="M12 6h.01"></path>
                                <path d="M12 10h.01"></path><path d="M12 14h.01"></path>
                                <path d="M16 10h.01"></path><path d="M16 14h.01"></path>
                                <path d="M8 10h.01"></path><path d="M8 14h.01"></path>
                            </svg>
                        </span>
                        <span>Integrada</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('mapa_executivo') %}
                    <button type="button" class="glass-nav-btn" data-tab="aba-mapa-assistencial" onclick="abrirModoMapaAssistencial('EXECUTIVO', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="4" y="2" width="16" height="20" rx="2" ry="2"></rect>
                                <path d="M9 22v-4h6v4"></path>
                                <path d="M8 6h.01"></path><path d="M16 6h.01"></path><path d="M12 6h.01"></path>
                                <path d="M12 10h.01"></path><path d="M12 14h.01"></path>
                                <path d="M16 10h.01"></path><path d="M16 14h.01"></path>
                                <path d="M8 10h.01"></path><path d="M8 14h.01"></path>
                            </svg>
                        </span>
                        <span>Mapa Assistencial</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('ocorrencia_cc_externo') %}
                    <button type="button" id="btn-menu-registro-ocorrencia-root" class="glass-nav-btn" onclick="abrirModalRegistroOcorrenciaRoot()">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                                <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                            </svg>
                        </span>
                        <span>Registro Ocorrência</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('historico_ocorrencias') %}
                    <button type="button" id="btn-menu-historico-ocorrencias" class="glass-nav-btn" data-tab="aba-historico-ocorrencias" onclick="abrirHistoricoOcorrenciasMapa(this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                                <polyline points="14 2 14 8 20 8"></polyline>
                                <line x1="16" y1="13" x2="8" y2="13"></line>
                                <line x1="16" y1="17" x2="8" y2="17"></line>
                            </svg>
                        </span>
                        <span>Histórico de Ocorrência</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('solicitacoes_he_aprovar') %}
                    <button type="button" id="btn-menu-solicitacoes-he" class="glass-nav-btn" data-tab="aba-solicitacoes-he" onclick="trocarAba('aba-solicitacoes-he', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <circle cx="12" cy="12" r="10"></circle>
                                <polyline points="12 6 12 12 16 14"></polyline>
                            </svg>
                        </span>
                        <span>Solicitações de HE</span>
                        <span id="badge-nav-sol-he" class="nav-badge-count" style="display:none;">0</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('convites_acesso') %}
                    <button type="button" class="glass-nav-btn" data-tab="aba-convites" onclick="trocarAba('aba-convites', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"></path></svg>
                        </span>
                        <span>Convites de Acesso</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('gestao_perfis') %}
                    <button type="button" class="glass-nav-btn" data-tab="aba-gestores" onclick="trocarAba('aba-gestores', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
                        </span>
                        <span>Gestão de Perfis</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('integracao_senior') %}
                    <button type="button" class="glass-nav-btn" data-tab="aba-etl" onclick="trocarAba('aba-etl', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="12" cy="5" rx="9" ry="3"></ellipse><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path></svg>
                        </span>
                        <span>Integração Senior</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('dashboard_powerbi') %}
                    <button type="button" class="glass-nav-btn" data-tab="aba-dashboard" onclick="trocarAba('aba-dashboard', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
                        </span>
                        <span>Dashboard</span>
                    </button>
                    {% endif %}

                    {% if tem_perm('configuracao_global') %}
                    <button type="button" id="btn-menu-config-global" class="glass-nav-btn" data-tab="aba-configuracao-global" onclick="abrirHubConfigGlobal(this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
                        </span>
                        <span>Configuração Global</span>
                    </button>
                    {% endif %}
                </nav>
            </div>
        </div>

        <div class="sidebar-footer">
            <div class="user-glass-card" tabindex="0" role="button" onclick="abrirModalMeuPerfil()" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();abrirModalMeuPerfil();}" title="Clique para ver seus Centros de Custo e alterar sua senha" style="cursor: pointer;">
                <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
                    <div class="user-name">{{ usuario }}</div>
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" style="opacity:0.85; flex-shrink:0;">
                        <circle cx="12" cy="12" r="3"></circle>
                        <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
                    </svg>
                </div>
                <div class="user-meta">
                    <span class="user-cracha">Crachá: {{ cracha }}</span>
                    <span id="sidebar-badge-perfil-nome" class="badge-role {{ 'badge-root' if perfil == 'ROOT' else 'badge-gestor' }}">
                        {{ (g.perfil_nome if g is defined and g.perfil_nome is defined and g.perfil_nome else ('ADMIN' if perfil == 'ROOT' else 'GESTOR')) }}
                    </span>
                </div>
                <div id="sidebar-user-ccs-preview" style="margin-top: 8px; padding-top: 7px; border-top: 1px solid rgba(255,255,255,0.12); font-size: 0.7rem; color: #cbd5e1; line-height: 1.35;">
                    Carregando setor...
                </div>
            </div>
            <a href="/logout" class="btn-logout">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                    <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
                    <polyline points="16 17 21 12 16 7"></polyline>
                    <line x1="21" y1="12" x2="9" y2="12"></line>
                </svg>
                <span>Sair</span>
            </a>
        </div>
    </aside>

    <div class="main-wrapper">
        <div class="mobile-topbar">
            <button type="button" id="btn-menu-mobile" class="btn-menu-mobile" onclick="toggleSidebarMobile()" aria-label="Abrir menu" aria-expanded="false">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
            </button>
            <span class="mobile-topbar-title" style="font-weight:700; font-size:0.95rem;">Análise de Hora Extra</span>
            <div class="mobile-topbar-actions">
                <span class="badge-role {{ 'badge-root' if perfil == 'ROOT' else 'badge-gestor' }}" onclick="abrirModalMeuPerfil()" style="cursor:pointer;">{{ (g.perfil_nome if g is defined and g.perfil_nome is defined and g.perfil_nome else ('ADMIN' if perfil == 'ROOT' else 'GESTOR')) }}</span>
                <a href="/logout" class="btn-logout-mobile" title="Encerrar sessão">Sair</a>
            </div>
        </div>

        <main class="container">
            {% if tem_alguma_perm('faltas_visao_global', 'faltas_analisar') %}
            <div id="kpi-grid" class="{{ 'kpi-grid-root' if tem_perm('faltas_visao_global') else 'kpi-grid-gestor' }}">

                <section class="premium-kpi-panel" style="margin-bottom: 0; border-top: 4px solid #1e3a8a;">
                    <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
                        <div class="premium-kpi-header" style="margin-bottom:0; color:#1e3a8a;">
                            1 • Análise de Faltas &amp; Hora Extra
                        </div>
                        <span style="font-size:0.68rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#eff6ff; color:#1e40af; border:1px solid #bfdbfe; padding:3px 9px; border-radius:999px;">
                            Ponto &amp; Cobertura
                        </span>
                    </div>
                    <div class="premium-kpi-rings">
                        <div class="premium-kpi-ring-card ring-pendente">
                            <span class="premium-kpi-num" id="kpi-pendentes">--</span>
                            <span class="premium-kpi-lbl">Pendentes</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-analisada">
                            <span class="premium-kpi-num" id="kpi-analisadas">--</span>
                            <span class="premium-kpi-lbl">Analisadas</span>
                        </div>
                        {% if tem_perm('faltas_visao_global') %}
                        <div class="premium-kpi-ring-card ring-info">
                            <span class="premium-kpi-num" id="kpi-gestores">--</span>
                            <span class="premium-kpi-lbl">Gestores Ativos</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-neutro">
                            <span class="premium-kpi-num" id="kpi-convites">--</span>
                            <span class="premium-kpi-lbl">Convites Ativos</span>
                        </div>
                        {% endif %}
                    </div>
                    <div class="premium-kpi-footer-pill">Controle de Absenteísmo e Hora Extra • FUNFARME</div>
                </section>

                {% if tem_perm('faltas_visao_global') %}
                <section class="premium-kpi-panel" style="margin-bottom: 0; border-top: 4px solid #059669; background: linear-gradient(180deg, #f0fdf4 0%, #ffffff 36%);">
                    <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
                        <div class="premium-kpi-header" style="margin-bottom:0; color:#065f46;">
                            2 • Mapa Assistencial &amp; Censo MV
                        </div>
                        <span style="font-size:0.68rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#ecfdf5; color:#047857; border:1px solid #a7f3d0; padding:3px 9px; border-radius:999px;">
                            Leitos &amp; Dimensionamento
                        </span>
                    </div>
                    <div class="premium-kpi-rings">
                        <div class="premium-kpi-ring-card ring-analisada">
                            <span class="premium-kpi-num" id="vg-mkpi-programadas">--</span>
                            <span class="premium-kpi-lbl">Programadas</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-pendente">
                            <span class="premium-kpi-num" id="vg-mkpi-pendentes">--</span>
                            <span class="premium-kpi-lbl">Pend. Envio</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-info">
                            <span class="premium-kpi-num" id="vg-mkpi-internados">--</span>
                            <span class="premium-kpi-lbl">Internados</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-neutro">
                            <span class="premium-kpi-num" id="vg-mkpi-leitos">--</span>
                            <span class="premium-kpi-lbl">Leitos Op/Vag</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-info">
                            <span class="premium-kpi-num" id="vg-mkpi-colaboradores">--</span>
                            <span class="premium-kpi-lbl">Equipe Efetiva</span>
                        </div>
                    </div>
                    <div class="premium-kpi-footer-pill" id="vg-mkpi-footer" style="background:#ecfdf5; color:#065f46; border:1px solid #a7f3d0;">
                        Dimensionamento Assistencial em Tempo Real • FUNFARME
                    </div>
                </section>
                {% endif %}
            </div>
            {% endif %}

            {% if tem_alguma_perm('faltas_visao_global', 'faltas_analisar') %}
            {% include 'visao_global.html' %}
            {% endif %}

            {% if tem_alguma_perm('prog_gerar_relatorio', 'prog_consultar_relatorios') %}
            {% include 'programacao_assistencial.html' %}
            {% endif %}

            {% if tem_alguma_perm('mapa_integrada', 'mapa_executivo') %}
            {% include 'mapa_assistencial.html' %}
            {% endif %}

            {% if tem_perm('historico_ocorrencias') %}
            {% include 'historico_ocorrencias.html' %}
            {% endif %}

            {% if tem_perm('solicitacoes_he_aprovar') %}
            {% include 'solicitacoes_he.html' %}
            {% endif %}

            {% if tem_perm('convites_acesso') %}
            {% include 'convite.html' %}
            {% endif %}

            {% if tem_perm('gestao_perfis') %}
            {% include 'gestao_perfis.html' %}
            {% endif %}

            {% if tem_perm('integracao_senior') %}
            {% include 'integracao_senior.html' %}
            {% endif %}

            {% if tem_perm('dashboard_powerbi') %}
            {% include 'dashboard_powerbi.html' %}
            {% endif %}

            {% if tem_perm('configuracao_global') %}
            {% include 'configuracao_global.html' %}
            {% endif %}
        </main>
    </div>

    {% if tem_perm('ocorrencia_cc_externo') %}
    <div id="modal-registro-ocorrencia-root" class="modal-backdrop modal-top" onclick="fecharModalRegistroOcorrenciaRoot()">
        <div class="modal-card" style="max-width: 560px;" onclick="event.stopPropagation()">
            <div class="modal-header">
                <div>
                    <h3>Registro de Ocorrência • CC Externo / Apoio</h3>
                    <div class="modal-info">Exclusivo para Centros de Custo não mapeados em HCM ou HB (ex.: Copa, apoio, áreas administrativas)</div>
                </div>
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalRegistroOcorrenciaRoot()">Fechar</button>
            </div>

            <form id="form-registro-ocorrencia-root" onsubmit="salvarRegistroOcorrenciaRoot(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
                <div class="field-group" style="margin:0;">
                    <label for="ror-filtro-cc">Filtrar Centro de Custo (Fora de HCM / HB)</label>
                    <input
                        type="text"
                        id="ror-filtro-cc"
                        class="input-control"
                        placeholder="Digite o código ou nome do setor (ex.: Copa)..."
                        oninput="filtrarSelectCCsNaoMapeadosRoot()"
                    >
                </div>

                <div class="field-group" style="margin:0;">
                    <label for="ror-select-cc">Centro de Custo *</label>
                    <select id="ror-select-cc" class="select-control" required>
                        <option value="">Carregando Centros de Custo...</option>
                    </select>
                </div>

                <div style="display:grid; grid-template-columns: 1fr 1fr; gap:12px;">
                    <div class="field-group" style="margin:0;">
                        <label for="ror-data">Data da Ocorrência *</label>
                        <input type="date" id="ror-data" class="input-control" required>
                    </div>

                    <div class="field-group" style="margin:0;">
                        <label for="ror-turno">Turno *</label>
                        <select id="ror-turno" class="select-control" required>
                            <option value="DIURNO" selected>Diurno</option>
                            <option value="NOTURNO">Noturno</option>
                        </select>
                    </div>
                </div>

                <div class="field-group" style="margin:0;">
                    <label for="ror-relato">Descrição / Relato da Ocorrência *</label>
                    <textarea
                        id="ror-relato"
                        class="textarea-control"
                        style="min-height: 110px;"
                        placeholder="Descreva detalhadamente a ocorrência registrada neste Centro de Custo..."
                        required
                    ></textarea>
                </div>

                <div style="background:#eff6ff; border:1px solid #bfdbfe; border-radius:10px; padding:10px 12px; font-size:0.78rem; color:#1e40af; line-height:1.45;">
                    Este registro será salvo e exibido imediatamente no <strong>Histórico de Ocorrência</strong> junto com as demais ocorrências do sistema.
                </div>

                <div class="modal-actions" style="margin-top:4px;">
                    <button type="button" class="btn btn-secondary" onclick="fecharModalRegistroOcorrenciaRoot()">Cancelar</button>
                    <button type="submit" id="btn-salvar-ror" class="btn btn-success">Salvar Ocorrência</button>
                </div>
            </form>
        </div>
    </div>
    {% endif %}

    <div id="modal-meu-perfil" class="modal-backdrop" onclick="fecharModalMeuPerfil()">
        <div class="modal-card" style="max-width: 500px;" onclick="event.stopPropagation()">
            <div class="modal-header">
                <div>
                    <h3>Meu Perfil e Segurança</h3>
                    <div class="modal-info">{{ usuario }} • Crachá {{ cracha }}</div>
                </div>
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalMeuPerfil()">Fechar</button>
            </div>

            <div class="modal-body-scroll">
                <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 12px 14px; margin-bottom: 16px;">
                    <div style="font-size: 0.76rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.03em; color: #475569; margin-bottom: 8px;">
                        {{ 'Acesso Global (Todos os Setores)' if (escopo_global_ativo is defined and escopo_global_ativo()) else 'Centros de Custo Vinculados ao Meu Perfil' }}
                    </div>
                    <div id="meu-perfil-lista-ccs" style="display: flex; flex-wrap: wrap; gap: 6px;">
                        <span style="font-size:0.82rem; color:#64748b;">Carregando vínculos...</span>
                    </div>
                </div>

                <form id="form-alterar-propria-senha" onsubmit="salvarPropriaSenha(event)" style="display: flex; flex-direction: column; gap: 12px;">
                    <div style="font-size: 0.88rem; font-weight: 800; color: #0f172a; border-bottom: 1px solid #f1f5f9; padding-bottom: 6px;">
                        Alterar Minha Senha
                    </div>

                    <div id="mp-erro-box" style="display:none; padding: 9px 12px; border-radius: 10px; background: #fef2f2; border: 1px solid #fca5a5; color: #b91c1c; font-size: 0.82rem; font-weight: 700;"></div>

                    <div class="field-group" style="margin-bottom: 0;">
                        <label for="mp-cpf">Número do CPF *</label>
                        <input
                            type="text"
                            id="mp-cpf"
                            class="input-control"
                            maxlength="14"
                            placeholder="000.000.000-00"
                            oninput="mascaraCpfPerfil(this)"
                            required
                        >
                    </div>

                    <div class="field-group" style="margin-bottom: 0;">
                        <label for="mp-senha-antiga">Senha Atual (antiga) *</label>
                        <div class="mp-pass-wrap">
                            <input
                                type="password"
                                id="mp-senha-antiga"
                                class="input-control"
                                placeholder="Digite sua senha atual"
                                required
                            >
                            <button type="button" class="mp-pass-toggle" onclick="alternarVisibilidadeSenhaMP('mp-senha-antiga')" aria-label="Mostrar ou ocultar senha atual">
                                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
                            </button>
                        </div>
                    </div>

                    <div class="mp-senha-grid" style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <div class="field-group" style="margin-bottom: 0;">
                            <label for="mp-nova-senha">Nova Senha *</label>
                            <div class="mp-pass-wrap">
                                <input
                                    type="password"
                                    id="mp-nova-senha"
                                    class="input-control"
                                    minlength="6"
                                    placeholder="Mínimo 6 caracteres"
                                    oninput="atualizarChecklistSenhaMP()"
                                    required
                                >
                                <button type="button" class="mp-pass-toggle" onclick="alternarVisibilidadeSenhaMP('mp-nova-senha')" aria-label="Mostrar ou ocultar nova senha">
                                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
                                </button>
                            </div>
                        </div>

                        <div class="field-group" style="margin-bottom: 0;">
                            <label for="mp-confirmar-senha">Confirmar Nova Senha *</label>
                            <div class="mp-pass-wrap">
                                <input
                                    type="password"
                                    id="mp-confirmar-senha"
                                    class="input-control"
                                    minlength="6"
                                    placeholder="Repita a nova senha"
                                    oninput="atualizarChecklistSenhaMP()"
                                    required
                                >
                                <button type="button" class="mp-pass-toggle" onclick="alternarVisibilidadeSenhaMP('mp-confirmar-senha')" aria-label="Mostrar ou ocultar confirmação de senha">
                                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
                                </button>
                            </div>
                        </div>
                    </div>

                    <div class="mp-senha-rules" aria-live="polite">
                        <span id="mp-rule-len" class="mp-rule-item">• Mínimo de 6 caracteres</span>
                        <span id="mp-rule-match" class="mp-rule-item">• Senhas iguais</span>
                    </div>

                    <div class="modal-actions" style="margin-top: 6px;">
                        <button type="button" class="btn btn-secondary" onclick="fecharModalMeuPerfil()">Cancelar</button>
                        <button type="submit" class="btn btn-primary" id="btn-salvar-propria-senha">Salvar Nova Senha</button>
                    </div>
                </form>
            </div>
        </div>
    </div>

    <div id="modal-confirmacao" class="modal-backdrop modal-top" onclick="fecharModalConfirmacao()">
        <div class="modal-card confirm-card" onclick="event.stopPropagation()">
            <div class="confirm-icon-danger" aria-hidden="true">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path>
                    <line x1="12" y1="9" x2="12" y2="13"></line>
                    <line x1="12" y1="17" x2="12.01" y2="17"></line>
                </svg>
            </div>
            <h3 class="confirm-title" id="confirm-titulo">Confirmar</h3>
            <p class="confirm-desc" id="confirm-mensagem">Tem certeza?</p>
            <div class="confirm-actions">
                <button type="button" class="btn btn-secondary" onclick="fecharModalConfirmacao()">Cancelar</button>
                <button type="button" class="btn btn-danger" id="btn-confirmar-acao">Confirmar</button>
            </div>
        </div>
    </div>

    <div id="toast-msg" class="toast" role="status" aria-live="polite"></div>

    <div id="modal-sessao-derrubada" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(15, 23, 42, 0.90); backdrop-filter: blur(10px); z-index: 999999; align-items: center; justify-content: center;">
        <div style="background: #1e293b; border: 1px solid #ef4444; border-radius: 16px; padding: 32px 24px; max-width: 430px; width: 92%; text-align: center; box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.6);">
            <div style="background: rgba(239, 68, 68, 0.15); width: 64px; height: 64px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 16px auto; border: 1px solid rgba(239, 68, 68, 0.3);">
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#ef4444" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path>
                    <line x1="12" y1="9" x2="12" y2="13"></line>
                    <line x1="12" y1="17" x2="12.01" y2="17"></line>
                </svg>
            </div>
            <h3 style="color: #ffffff; font-size: 1.25rem; margin-bottom: 10px; font-weight: 700;" id="titulo-modal-sessao">
                Acesso Simultâneo Detectado
            </h3>
            <p style="color: #cbd5e1; font-size: 0.92rem; line-height: 1.5; margin-bottom: 18px;" id="msg-detalhe-sessao">
                Detectamos um novo login com o seu usuário em outro dispositivo. Por segurança, esta sessão será desconectada.
            </p>
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(239, 68, 68, 0.3); border-radius: 10px; padding: 12px; margin-bottom: 20px;">
                <div style="color: #fca5a5; font-size: 0.82rem; font-weight: 600; margin-bottom: 8px;">
                    Desconectando automaticamente em <strong id="contador-segundos" style="font-size: 1rem; color: #ffffff;">30</strong> segundos...
                </div>
                <div style="width: 100%; height: 6px; background: #334155; border-radius: 4px; overflow: hidden;">
                    <div id="barra-progresso-sessao" style="width: 100%; height: 100%; background: #ef4444; transition: width 1s linear;"></div>
                </div>
            </div>
            <button type="button" onclick="redirecionarLoginImediato()" style="width: 100%; padding: 12px; background: #ef4444; color: #ffffff; border: none; border-radius: 8px; font-weight: 700; font-size: 0.95rem; cursor: pointer; transition: background 0.2s;">
                Ir para o Login Agora
            </button>
        </div>
    </div>

    <script>
        let sessaoJaDerrubada = false;
        let intervaloContagem = null;
        let intervaloHeartbeat = null;
        let motivoDesconexaoAtual = "outro_dispositivo";
        let meuPerfilCache = null;
        let ccsNaoMapeadosRootCache = [];

        const _bodyDataset = document.body ? document.body.dataset : {};
        const PERFIL_LOGADO = _bodyDataset.perfil || "";

        let _permissoesArray = [];
        try {
            const _rawPerms = (_bodyDataset.permissoes || "").trim();
            if (_rawPerms) {
                const _parsed = JSON.parse(_rawPerms);
                if (Array.isArray(_parsed)) _permissoesArray = _parsed;
            }
        } catch (_) {
            _permissoesArray = [];
        }

        const PERMISSOES_USUARIO = new Set(_permissoesArray);
        const ESCOPO_GLOBAL_USUARIO = _bodyDataset.escopoGlobal === "1";
        const IS_SUPERADMIN_USUARIO = _bodyDataset.superadmin === "1" || PERFIL_LOGADO === "ROOT";

        window.normalizarTextoBusca = function (valor) {
            return String(valor || "")
                .normalize("NFD")
                .replace(/[\u0300-\u036f]/g, "")
                .toLowerCase()
                .replace(/\s+/g, " ")
                .trim();
        };

        window.gerarSkeletonCardsHtml = function (quantidade = 6) {
            return Array.from({ length: quantidade }).map(() => `
                <div class="skeleton-card" aria-hidden="true">
                    <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
                        <div class="skeleton-line" style="width:45%;"></div>
                        <div class="skeleton-line" style="width:22%; height:18px;"></div>
                    </div>
                    <div class="skeleton-line" style="width:78%; height:15px;"></div>
                    <div class="skeleton-line" style="width:60%;"></div>
                    <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:4px;">
                        <div class="skeleton-box" style="height:44px; border-radius:10px;"></div>
                        <div class="skeleton-box" style="height:44px; border-radius:10px;"></div>
                    </div>
                </div>
            `).join("");
        };

        window.gerarSkeletonLinhasTabelaHtml = function (colunas = 6, linhas = 5) {
            return Array.from({ length: linhas }).map(() => `
                <tr aria-hidden="true">
                    ${Array.from({ length: colunas }).map((_, idx) => `
                        <td><div class="skeleton-line" style="width:${idx === 0 ? "55%" : (idx === colunas - 1 ? "70%" : "82%")};"></div></td>
                    `).join("")}
                </tr>
            `).join("");
        };

        function temPermissaoUI(codigo) {
            if (IS_SUPERADMIN_USUARIO) return true;
            return PERMISSOES_USUARIO.has(codigo);
        }

        function redirecionarLoginImediato() {
            clearInterval(intervaloContagem);
            window.location.href = `/login?motivo=${encodeURIComponent(motivoDesconexaoAtual)}`;
        }

        function exibirModalSessao(titulo, mensagem, motivo = "outro_dispositivo") {
            if (sessaoJaDerrubada) return;
            sessaoJaDerrubada = true;
            motivoDesconexaoAtual = motivo;
            clearInterval(intervaloHeartbeat);

            const mainWrapper = document.querySelector(".main-wrapper");
            const sidebar = document.getElementById("sidebar");
            if (mainWrapper) { mainWrapper.style.pointerEvents = "none"; mainWrapper.style.filter = "blur(4px)"; }
            if (sidebar) { sidebar.style.pointerEvents = "none"; sidebar.style.filter = "blur(4px)"; }

            const modal = document.getElementById("modal-sessao-derrubada");
            const elContador = document.getElementById("contador-segundos");
            const elBarra = document.getElementById("barra-progresso-sessao");

            document.getElementById("titulo-modal-sessao").innerText = titulo;
            document.getElementById("msg-detalhe-sessao").innerText = mensagem;
            modal.style.display = "flex";

            let tempoRestante = 30;
            elContador.innerText = tempoRestante;
            elBarra.style.width = "100%";

            intervaloContagem = setInterval(() => {
                tempoRestante--;
                elContador.innerText = tempoRestante;
                elBarra.style.width = Math.max(0, (tempoRestante / 30) * 100) + "%";
                if (tempoRestante <= 0) {
                    clearInterval(intervaloContagem);
                    window.location.href = `/login?motivo=${encodeURIComponent(motivoDesconexaoAtual)}`;
                }
            }, 1000);
        }

        const _fetchOriginal = window.fetch;
        window.fetch = async (...args) => {
            const resp = await _fetchOriginal(...args);
            if (resp.status === 401 && !sessaoJaDerrubada) {
                const data = await resp.clone().json().catch(() => ({}));
                if (data.sessao_expirada) {
                    const ehInatividade = data.motivo === "inatividade";
                    exibirModalSessao(
                        ehInatividade ? "Sessão Expirada por Inatividade" : "Acesso Simultâneo Detectado",
                        data.mensagem || "Detectamos que sua conta foi conectada em outro dispositivo. Esta sessão será desconectada.",
                        data.motivo || "outro_dispositivo"
                    );
                }
            }
            return resp;
        };

        async function checarSessaoAtiva() {
            if (sessaoJaDerrubada) return;
            try { await fetch("/api/verificar-sessao", { method: "GET", cache: "no-store" }); } catch (_) {}
        }
        intervaloHeartbeat = setInterval(checarSessaoAtiva, 25000);

        window.addEventListener("pageshow", (event) => {
            if (event.persisted) checarSessaoAtiva();
        });

        (function () {
            const TEMPO_INATIVIDADE_MS = 30 * 60 * 1000;
            let timerInatividade;
            function resetarTimerInatividade() {
                if (sessaoJaDerrubada) return;
                clearTimeout(timerInatividade);
                timerInatividade = setTimeout(desconectarPorInatividade, TEMPO_INATIVIDADE_MS);
            }
            async function desconectarPorInatividade() {
                if (sessaoJaDerrubada) return;
                try { await _fetchOriginal("/api/logout", { method: "POST" }); } catch (_) {}
                exibirModalSessao(
                    "Sessão Expirada por Inatividade",
                    "Sua sessão ficou inativa por 30 minutos sem atividade no sistema. Por medida de segurança, você será desconectado.",
                    "inatividade"
                );
            }
            ["mousemove", "mousedown", "keypress", "scroll", "touchstart", "click"].forEach(evento => {
                window.addEventListener(evento, resetarTimerInatividade, true);
            });
            resetarTimerInatividade();
        })();

        let listaCCsGlobal = [];

        function toggleSidebarMobile() {
            const sidebar = document.getElementById("sidebar");
            const overlay = document.getElementById("sidebar-overlay");
            const btnMobile = document.getElementById("btn-menu-mobile");
            const aberto = sidebar.classList.toggle("open");
            overlay.classList.toggle("open", aberto);
            if (btnMobile) btnMobile.setAttribute("aria-expanded", aberto ? "true" : "false");
        }

        function mostrarToast(msg, erro = false) {
            const t = document.getElementById("toast-msg");
            t.innerText = msg;
            t.style.background = erro ? "#dc2626" : "#059669";
            t.style.display = "block";
            setTimeout(() => { t.style.display = "none"; }, 5000);
        }

        function exibirErroMeuPerfil(msg) {
            const box = document.getElementById("mp-erro-box");
            if (!box) return;
            if (!msg) {
                box.style.display = "none";
                box.innerText = "";
                return;
            }
            box.innerText = msg;
            box.style.display = "block";
        }

        function mascaraCpfPerfil(input) {
            let v = input.value.replace(/\D/g, "").slice(0, 11);
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d{1,2})$/, "$1-$2");
            input.value = v;
        }

        function alternarVisibilidadeSenhaMP(inputId) {
            const inp = document.getElementById(inputId);
            if (!inp) return;
            inp.type = inp.type === "password" ? "text" : "password";
        }

        function atualizarChecklistSenhaMP() {
            const nova = document.getElementById("mp-nova-senha")?.value || "";
            const conf = document.getElementById("mp-confirmar-senha")?.value || "";
            const rLen = document.getElementById("mp-rule-len");
            const rMatch = document.getElementById("mp-rule-match");

            const okLen = nova.length >= 6;
            const okMatch = nova.length > 0 && nova === conf;

            if (rLen) {
                rLen.classList.toggle("is-valid", okLen);
                rLen.innerText = (okLen ? "✓ " : "• ") + "Mínimo de 6 caracteres";
            }
            if (rMatch) {
                rMatch.classList.toggle("is-valid", okMatch);
                rMatch.innerText = (okMatch ? "✓ " : "• ") + "Senhas iguais";
            }
        }

        async function carregarDadosMeuPerfil() {
            try {
                const res = await fetch("/api/meu-perfil", { cache: "no-store" });
                const d = await res.json();
                if (!d.sucesso || !d.perfil) return null;
                meuPerfilCache = d.perfil;

                const badgeSidebar = document.getElementById("sidebar-badge-perfil-nome");
                if (badgeSidebar && d.perfil.perfil_nome) {
                    badgeSidebar.innerText = d.perfil.perfil_nome;
                }

                const sidebarPreview = document.getElementById("sidebar-user-ccs-preview");
                const bannerGestorCCs = document.getElementById("lbl-gestor-ccs-vinculados");

                if (d.perfil.escopo_global || d.perfil.is_superadmin) {
                    if (sidebarPreview) {
                        sidebarPreview.innerHTML = "<span>Setor: <strong>Todos (Visão Global)</strong></span>";
                    }
                } else if (d.perfil.centros_custo && d.perfil.centros_custo.length) {
                    const primeiro = d.perfil.centros_custo[0].label;
                    const extras = d.perfil.centros_custo.length - 1;
                    if (sidebarPreview) {
                        sidebarPreview.innerHTML = extras > 0
                            ? `<span>CC: <strong>${primeiro}</strong> (+${extras})</span>`
                            : `<span>CC: <strong>${primeiro}</strong></span>`;
                    }
                    if (bannerGestorCCs) {
                        bannerGestorCCs.innerText = d.perfil.centros_custo.map(c => c.label).join(" • ");
                    }
                } else {
                    if (sidebarPreview) sidebarPreview.innerHTML = "<span>Nenhum CC vinculado</span>";
                    if (bannerGestorCCs) bannerGestorCCs.innerText = "Nenhum Centro de Custo vinculado";
                }

                return d.perfil;
            } catch (e) {
                return null;
            }
        }

        async function abrirModalMeuPerfil() {
            document.getElementById("form-alterar-propria-senha").reset();
            ["mp-senha-antiga", "mp-nova-senha", "mp-confirmar-senha"].forEach(id => {
                const el = document.getElementById(id);
                if (el) el.type = "password";
            });
            atualizarChecklistSenhaMP();
            exibirErroMeuPerfil("");
            const modal = document.getElementById("modal-meu-perfil");
            const containerCCs = document.getElementById("meu-perfil-lista-ccs");
            containerCCs.innerHTML = '<span style="font-size:0.82rem; color:#64748b;">Carregando vínculos...</span>';
            modal.style.display = "flex";

            const perfilData = await carregarDadosMeuPerfil();
            if (!perfilData) {
                containerCCs.innerHTML = '<span style="font-size:0.82rem; color:#dc2626;">Não foi possível carregar os Centros de Custo.</span>';
                return;
            }

            if (perfilData.escopo_global || perfilData.is_superadmin) {
                containerCCs.innerHTML = `<span class="status-pill pill-analisada">${perfilData.perfil_nome || "Acesso Global"} • Todos os Centros de Custo</span>`;
            } else if (perfilData.centros_custo && perfilData.centros_custo.length) {
                containerCCs.innerHTML = perfilData.centros_custo.map(cc => `
                    <span style="display:inline-flex; align-items:center; padding:5px 10px; border-radius:999px; background:#eff6ff; border:1px solid #bfdbfe; color:#1e40af; font-size:0.76rem; font-weight:700;">
                        ${cc.label}
                    </span>
                `).join("");
            } else {
                containerCCs.innerHTML = '<span style="font-size:0.82rem; color:#64748b;">Nenhum Centro de Custo vinculado.</span>';
            }
        }

        function fecharModalMeuPerfil() {
            exibirErroMeuPerfil("");
            document.getElementById("modal-meu-perfil").style.display = "none";
        }

        async function salvarPropriaSenha(e) {
            e.preventDefault();
            exibirErroMeuPerfil("");

            const cpf = document.getElementById("mp-cpf").value.trim();
            const senhaAntiga = document.getElementById("mp-senha-antiga").value.trim();
            const novaSenha = document.getElementById("mp-nova-senha").value.trim();
            const confirmarSenha = document.getElementById("mp-confirmar-senha").value.trim();

            if (novaSenha !== confirmarSenha) {
                exibirErroMeuPerfil("Senha não combina");
                mostrarToast("Senha não combina", true);
                return;
            }
            if (novaSenha.length < 6) {
                exibirErroMeuPerfil("A nova senha deve ter no mínimo 6 caracteres.");
                mostrarToast("A nova senha deve ter no mínimo 6 caracteres.", true);
                return;
            }

            const btn = document.getElementById("btn-salvar-propria-senha");
            btn.disabled = true;
            btn.classList.add("is-loading");
            btn.innerText = "Salvando...";

            try {
                const res = await fetch("/api/meu-perfil/alterar-senha", {
                    method: "PUT",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ cpf, senha_antiga: senhaAntiga, nova_senha: novaSenha, confirmar_senha: confirmarSenha }),
                });
                const d = await res.json();
                if (!d.sucesso) {
                    exibirErroMeuPerfil(d.mensagem || "Erro ao alterar senha.");
                    mostrarToast(d.mensagem || "Erro ao alterar senha.", true);
                    return;
                }
                mostrarToast(d.mensagem || "Senha alterada com sucesso!");
                fecharModalMeuPerfil();
            } catch (err) {
                exibirErroMeuPerfil("Erro ao alterar senha.");
                mostrarToast("Erro ao alterar senha.", true);
            } finally {
                btn.disabled = false;
                btn.classList.remove("is-loading");
                btn.innerText = "Salvar Nova Senha";
            }
        }

        async function abrirModalRegistroOcorrenciaRoot() {
            if (!temPermissaoUI("ocorrencia_cc_externo")) return;
            const modal = document.getElementById("modal-registro-ocorrencia-root");
            if (!modal) return;

            const form = document.getElementById("form-registro-ocorrencia-root");
            if (form) form.reset();

            if (window.innerWidth <= 920) {
                document.getElementById("sidebar")?.classList.remove("open");
                document.getElementById("sidebar-overlay")?.classList.remove("open");
                document.getElementById("btn-menu-mobile")?.setAttribute("aria-expanded", "false");
            }

            const sel = document.getElementById("ror-select-cc");
            if (sel) sel.innerHTML = '<option value="">Carregando Centros de Custo...</option>';
            modal.style.display = "flex";

            try {
                const res = await fetch("/api/root/ccs-nao-mapeados", { cache: "no-store" });
                const d = await res.json();
                if (!d.sucesso) {
                    mostrarToast(d.mensagem || "Erro ao carregar Centros de Custo.", true);
                    return;
                }
                ccsNaoMapeadosRootCache = d.centros_custo || [];
                const inpData = document.getElementById("ror-data");
                if (inpData && d.data_padrao) inpData.value = d.data_padrao;
                filtrarSelectCCsNaoMapeadosRoot();
            } catch (_) {
                mostrarToast("Erro de conexão ao carregar Centros de Custo.", true);
            }
        }

        function fecharModalRegistroOcorrenciaRoot() {
            const modal = document.getElementById("modal-registro-ocorrencia-root");
            if (modal) modal.style.display = "none";
        }

        function filtrarSelectCCsNaoMapeadosRoot() {
            const sel = document.getElementById("ror-select-cc");
            if (!sel) return;
            const termo = window.normalizarTextoBusca(document.getElementById("ror-filtro-cc")?.value || "");
            const valorAtual = sel.value;

            const filtrados = termo
                ? ccsNaoMapeadosRootCache.filter(cc => window.normalizarTextoBusca(cc.label).includes(termo))
                : ccsNaoMapeadosRootCache;

            sel.innerHTML = '<option value="">Selecione o Centro de Custo...</option>' +
                filtrados.map(cc => {
                    const esc = String(cc.label || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
                    return `<option value="${esc}">${esc}</option>`;
                }).join("");

            if (valorAtual && filtrados.some(c => c.label === valorAtual)) {
                sel.value = valorAtual;
            }
        }

        async function salvarRegistroOcorrenciaRoot(e) {
            e.preventDefault();
            if (!temPermissaoUI("ocorrencia_cc_externo")) return;

            const ccLabel = (document.getElementById("ror-select-cc")?.value || "").trim();
            const dataProg = (document.getElementById("ror-data")?.value || "").trim();
            const turno = (document.getElementById("ror-turno")?.value || "DIURNO").trim().toUpperCase();
            const relato = (document.getElementById("ror-relato")?.value || "").trim();

            if (!ccLabel || !dataProg || relato.length < 5) {
                mostrarToast("Preencha o Centro de Custo, data e relato (mínimo 5 caracteres).", true);
                return;
            }

            const btn = document.getElementById("btn-salvar-ror");
            btn.disabled = true;
            btn.classList.add("is-loading");
            btn.innerText = "Salvando...";

            try {
                const res = await fetch("/api/root/registro-ocorrencia-cc-externo", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ centro_custo_label: ccLabel, data_programacao: dataProg, turno, relato }),
                });
                const d = await res.json();
                mostrarToast(d.mensagem, !d.sucesso);
                if (d.sucesso) {
                    fecharModalRegistroOcorrenciaRoot();
                    const secHist = document.getElementById("aba-historico-ocorrencias");
                    if (secHist && secHist.classList.contains("active") && typeof carregarHistoricoOcorrenciasMapa === "function") {
                        await carregarHistoricoOcorrenciasMapa();
                    }
                }
            } catch (_) {
                mostrarToast("Erro ao registrar ocorrência.", true);
            } finally {
                btn.disabled = false;
                btn.classList.remove("is-loading");
                btn.innerText = "Salvar Ocorrência";
            }
        }

        function fecharSubmenuProgramacao() {
            const submenu = document.getElementById("submenu-programacao");
            const chevron = document.getElementById("chevron-prog");
            const btnPai = document.getElementById("btn-menu-prog-pai");
            if (submenu) submenu.style.display = "none";
            if (chevron) chevron.style.transform = "rotate(0deg)";
            if (btnPai) btnPai.setAttribute("aria-expanded", "false");
        }

        function abrirModoMapaAssistencial(modo, btn) {
            window.MODO_MAPA_ASSISTENCIAL_ATIVO = modo;
            trocarAba("aba-mapa-assistencial", btn);
        }

        function trocarAba(idAba, btn) {
            const secao = document.getElementById(idAba);
            if (!secao) return;

            if (typeof fecharTodosMenusPerfil === "function") fecharTodosMenusPerfil();
            if (idAba !== "aba-programacao") fecharSubmenuProgramacao();

            const secHistOcorr = document.getElementById("aba-historico-ocorrencias");
            if (secHistOcorr && idAba !== "aba-historico-ocorrencias") {
                secHistOcorr.classList.remove("active");
            }

            document.querySelectorAll(".tab-content").forEach(el => el.classList.remove("active"));
            document.querySelectorAll(".glass-nav-btn").forEach(el => el.classList.remove("active"));
            secao.classList.add("active");
            if (btn) btn.classList.add("active");

            const kpiGrid = document.getElementById("kpi-grid");
            if (kpiGrid) kpiGrid.style.display = (idAba === "aba-faltas") ? "grid" : "none";

            if (window.innerWidth <= 920) {
                document.getElementById("sidebar").classList.remove("open");
                document.getElementById("sidebar-overlay").classList.remove("open");
                document.getElementById("btn-menu-mobile")?.setAttribute("aria-expanded", "false");
            }

            if (idAba === "aba-faltas") {
                if (typeof carregarFaltas === "function") carregarFaltas();
                carregarMetricasRoot();
            }
            else if (idAba === "aba-mapa-assistencial" && typeof carregarMapaAssistencial === "function") carregarMapaAssistencial();
            else if (idAba === "aba-solicitacoes-he" && typeof carregarSolicitacoesHoraExtraRoot === "function") carregarSolicitacoesHoraExtraRoot();
            else if (idAba === "aba-convites" && typeof carregarCentrosCusto === "function") carregarCentrosCusto();
            else if (idAba === "aba-gestores" && typeof carregarGestores === "function") carregarGestores();
            else if (idAba === "aba-etl" && typeof iniciarMonitoramentoETL === "function") iniciarMonitoramentoETL();
            else if (idAba === "aba-dashboard" && typeof inicializarAbaDashboard === "function") inicializarAbaDashboard();
            else if (idAba === "aba-configuracao-global" && typeof inicializarConfiguracaoGlobal === "function") inicializarConfiguracaoGlobal();

            if (typeof window.atualizarTabelasResponsivas === "function") {
                window.atualizarTabelasResponsivas();
            }
        }

        function abrirHubConfigGlobal(btn) {
            trocarAba("aba-configuracao-global", btn);
        }

        function toggleSubmenuProgramacao(btnPai) {
            const submenu = document.getElementById("submenu-programacao");
            const chevron = document.getElementById("chevron-prog");
            if (!submenu) return;

            const abrindo = submenu.style.display === "none" || submenu.style.display === "";
            submenu.style.display = abrindo ? "flex" : "none";
            if (chevron) chevron.style.transform = abrindo ? "rotate(180deg)" : "rotate(0deg)";
            if (btnPai) btnPai.setAttribute("aria-expanded", abrindo ? "true" : "false");
        }

        function abrirGerarRelatorioProgramacao(btnSub) {
            trocarAba("aba-programacao", btnSub);
            const btnPai = document.getElementById("btn-menu-prog-pai");
            if (btnPai) btnPai.classList.add("active");
            if (typeof alternarVisaoProgramacao === "function") alternarVisaoProgramacao("GERAR");
        }

        function abrirConsultarRelatoriosProgramacao(btnSub) {
            trocarAba("aba-programacao", btnSub);
            const btnPai = document.getElementById("btn-menu-prog-pai");
            if (btnPai) btnPai.classList.add("active");
            if (typeof alternarVisaoProgramacao === "function") alternarVisaoProgramacao("CONSULTAR");
        }

        function abrirModalConfirmacao({ titulo, mensagem, textoBotao = "Confirmar", onConfirm }) {
            const modal = document.getElementById("modal-confirmacao");
            const btnConfirmar = document.getElementById("btn-confirmar-acao");
            document.getElementById("confirm-titulo").innerText = titulo;
            document.getElementById("confirm-mensagem").innerHTML = mensagem;
            btnConfirmar.innerText = textoBotao;
            btnConfirmar.disabled = false;
            btnConfirmar.classList.remove("is-loading");
            btnConfirmar.onclick = async () => {
                btnConfirmar.disabled = true;
                btnConfirmar.classList.add("is-loading");
                btnConfirmar.innerText = "Processando...";
                try {
                    await onConfirm();
                } finally {
                    btnConfirmar.classList.remove("is-loading");
                    fecharModalConfirmacao();
                }
            };
            modal.style.display = "flex";
        }

        function fecharModalConfirmacao() {
            document.getElementById("modal-confirmacao").style.display = "none";
        }

        async function garantirCCsCarregados() {
            if (listaCCsGlobal.length > 0) return listaCCsGlobal;
            try {
                const res = await fetch("/api/centros-custo");
                if (res.ok) {
                    const d = await res.json();
                    if (d.sucesso && d.centros_custo) {
                        listaCCsGlobal = d.centros_custo;
                        return listaCCsGlobal;
                    }
                }
                const resT = await fetch("/api/centros-custo/transferencia");
                if (resT.ok) {
                    const dT = await resT.json();
                    listaCCsGlobal = dT.todos_centros_custo || dT.centros_custo || [];
                }
            } catch (e) {}
            return listaCCsGlobal;
        }

        function atualizarCardsAssistenciaisVisaoGlobal(dadosMapa) {
            if (!dadosMapa || !dadosMapa.resumo) return;
            const r = dadosMapa.resumo;
            const elProg = document.getElementById("vg-mkpi-programadas");
            if (elProg) elProg.innerText = `${r.unidades_programadas}/${r.total_unidades}`;
            const elPend = document.getElementById("vg-mkpi-pendentes");
            if (elPend) elPend.innerText = r.unidades_pendentes;
            const elInt = document.getElementById("vg-mkpi-internados");
            if (elInt) elInt.innerText = r.total_internados;
            const elLeit = document.getElementById("vg-mkpi-leitos");
            if (elLeit) elLeit.innerText = `${r.total_leitos_operacionais}/${r.total_leitos_vagos}`;
            const elCol = document.getElementById("vg-mkpi-colaboradores");
            if (elCol) elCol.innerText = r.total_colab_efetivos;
            const elFoot = document.getElementById("vg-mkpi-footer");
            if (elFoot) {
                elFoot.innerText = `Ref.: ${dadosMapa.data_br} (${dadosMapa.turno})` +
                    (r.censo_atualizado_em ? ` • Censo MV: ${r.censo_atualizado_em}` : "");
            }
        }

        function atualizarBadgeNavSolicitacoesHE(qtdPendentes) {
            const badge = document.getElementById("badge-nav-sol-he");
            if (!badge) return;
            const total = Number(qtdPendentes || 0);
            if (total > 0) {
                badge.innerText = total;
                badge.style.display = "inline-block";
            } else {
                badge.style.display = "none";
            }
        }

        async function carregarMetricasRoot() {
            if (!temPermissaoUI("faltas_visao_global")) return;
            try {
                const [resFaltas, resMapa] = await Promise.all([
                    fetch("/api/dashboard/metricas", { cache: "no-store" }),
                    fetch("/api/root/mapa-assistencial", { cache: "no-store" })
                ]);
                const dF = await resFaltas.json();
                if (dF.sucesso) {
                    const elP = document.getElementById("kpi-pendentes");
                    const elA = document.getElementById("kpi-analisadas");
                    const elG = document.getElementById("kpi-gestores");
                    const elC = document.getElementById("kpi-convites");
                    if (elP) elP.innerText = dF.kpis.pendentes;
                    if (elA) elA.innerText = dF.kpis.analisadas;
                    if (elG) elG.innerText = dF.kpis.gestores_ativos;
                    if (elC) elC.innerText = dF.kpis.convites_disponiveis;
                    atualizarBadgeNavSolicitacoesHE(dF.kpis.solicitacoes_he_pendentes);
                }
                const dM = await resMapa.json();
                if (dM.sucesso) {
                    atualizarCardsAssistenciaisVisaoGlobal(dM);
                }
            } catch (_) {}
        }

        function inicializarPrimeiraAbaPermitida() {
            const btnFaltas = document.getElementById("btn-nav-aba-faltas");
            if (btnFaltas) {
                trocarAba("aba-faltas", btnFaltas);
                return;
            }
            const primeiroBtnComAba = document.querySelector("#sidebar-nav-menu .glass-nav-btn[data-tab]");
            if (primeiroBtnComAba) {
                const tabId = primeiroBtnComAba.getAttribute("data-tab");
                if (tabId === "aba-programacao") {
                    toggleSubmenuProgramacao(primeiroBtnComAba);
                    const subBtn = document.querySelector("#submenu-programacao button");
                    if (subBtn) subBtn.click();
                } else {
                    primeiroBtnComAba.click();
                }
            }
        }

        (function iniciarCamadaResponsivaGlobal() {
            const SELETOR_IGNORAR = ".sql-result-table, .no-mobile-cards";

            function extrairCabecalhos(tabela) {
                const ths = tabela.querySelectorAll("thead th");
                if (!ths.length) return [];
                return Array.from(ths).map(th =>
                    (th.getAttribute("data-mobile-label") || th.innerText || "")
                        .replace(/\s+/g, " ")
                        .trim()
                );
            }

            function aplicarDataLabelsTabela(tabela) {
                if (!tabela || tabela.matches(SELETOR_IGNORAR)) return;

                const headers = extrairCabecalhos(tabela);
                if (!headers.length) return;

                tabela.classList.add("auto-responsive-table");

                const linhas = tabela.querySelectorAll("tbody tr");
                linhas.forEach(tr => {
                    const celulas = tr.querySelectorAll("td");
                    celulas.forEach((td, idx) => {
                        if (td.hasAttribute("colspan")) return;

                        const label = headers[idx] || "";
                        if (td.getAttribute("data-label") !== label) {
                            td.setAttribute("data-label", label);
                        }

                        const labelNorm = label.toLowerCase();
                        const temBotoes = td.querySelector("button, .btn, .perfil-action-menu, .cg-switch-label");
                        if (labelNorm === "ações" || labelNorm === "acao" || temBotoes) {
                            td.classList.add("td-actions-cell");
                        }
                    });
                });
            }

            function processarTodasTabelas(raiz = document) {
                if (raiz.nodeType !== 1 && raiz !== document) return;
                if (raiz.tagName === "TABLE") {
                    aplicarDataLabelsTabela(raiz);
                    return;
                }
                raiz.querySelectorAll("table").forEach(aplicarDataLabelsTabela);
            }

            document.addEventListener("blur", (e) => {
                const el = e.target;
                if (!el || el.tagName !== "INPUT") return;
                const tipo = (el.type || "text").toLowerCase();
                if (["text", "search", "email"].includes(tipo) && !el.readOnly && !el.disabled) {
                    const limpo = el.value.replace(/\s{2,}/g, " ").trim();
                    if (el.value !== limpo) el.value = limpo;
                }
            }, true);

            document.addEventListener("keydown", (e) => {
                if (e.key !== "Escape") return;
                const modaisAbertos = Array.from(document.querySelectorAll(".modal-backdrop"))
                    .filter(m => m.style.display === "flex");
                if (!modaisAbertos.length) return;
                const topo = modaisAbertos[modaisAbertos.length - 1];
                const btnFechar = topo.querySelector(".modal-header button, .modal-actions .btn-secondary");
                if (btnFechar) btnFechar.click();
            });

            let timerDebounce = null;
            const observador = new MutationObserver(() => {
                if (timerDebounce) return;
                timerDebounce = requestAnimationFrame(() => {
                    timerDebounce = null;
                    processarTodasTabelas(document);
                });
            });

            document.addEventListener("DOMContentLoaded", () => {
                processarTodasTabelas(document);
                observador.observe(document.body, { childList: true, subtree: true });
            });

            window.atualizarTabelasResponsivas = () => processarTodasTabelas(document);
        })();

        document.addEventListener("DOMContentLoaded", () => {
            carregarDadosMeuPerfil();
            inicializarPrimeiraAbaPermitida();
        });
    </script>
</body>
</html>
```

### Arquivo: `app/views/html/integracao_senior.html`
```html
<link rel="stylesheet" href="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css)">
<link rel="stylesheet" href="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/theme/material-darker.min.css](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/theme/material-darker.min.css)">
<link rel="stylesheet" href="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/show-hint.min.css](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/show-hint.min.css)">

<section id="aba-etl" class="tab-content">
    <div class="panel etl-panel-full">
        <div class="etl-topbar">
            <div class="etl-topbar-left">
                <h2 class="panel-title">Integração Senior &amp; Censo MV</h2>
                <span class="etl-recovery-pill" title="Persistido em agendamentos_config.json">
                    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        <polyline points="9 12 11 14 15 10"></polyline>
                    </svg>
                    <span>Auto-Recovery</span>
                </span>
            </div>

            <div class="etl-subnav" role="tablist">
                <button type="button" class="etl-subtab active" onclick="trocarSubAbaETL('sub-cargas', this)">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
                    </svg>
                    <span>Cargas &amp; Terminal</span>
                </button>

                <button type="button" class="etl-subtab" onclick="trocarSubAbaETL('sub-sql', this)">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <ellipse cx="12" cy="5" rx="9" ry="3"></ellipse>
                        <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path>
                        <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path>
                    </svg>
                    <span>Console SQL</span>
                </button>
            </div>
        </div>

        <div id="sub-cargas" class="etl-subview active">
            <div class="etl-grid">
                <div class="etl-card">
                    <div class="etl-card-header">
                        <div class="etl-card-title-wrap">
                            <div class="etl-card-icon icon-blue">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                                    <line x1="16" y1="2" x2="16" y2="6"></line>
                                    <line x1="8" y1="2" x2="8" y2="6"></line>
                                    <line x1="3" y1="10" x2="21" y2="10"></line>
                                </svg>
                            </div>
                            <div>
                                <h4>Ocorrências (D-15)</h4>
                                <span class="etl-card-sub">Sincronização de faltas</span>
                            </div>
                        </div>
                        <span id="badge-sched-faltas" class="sched-badge sched-off">MANUAL</span>
                    </div>

                    <div class="sched-box">
                        <div class="sched-controls">
                            <div class="input-unit-wrap">
                                <input
                                    type="number"
                                    id="intervalo-faltas"
                                    class="sched-input"
                                    value="2"
                                    min="0.1"
                                    step="0.1"
                                    placeholder="Ex: 2"
                                >
                                <span class="input-unit-suffix">horas</span>
                            </div>
                            <button type="button" id="btn-sched-faltas" class="btn-etl-sched btn-sched-activate" onclick="alternarAgendamento('faltas')">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <polyline points="12 6 12 12 16 14"></polyline>
                                </svg>
                                <span>Agendar</span>
                            </button>
                        </div>

                        <div id="clock-panel-faltas" class="sched-clock-clean" style="display:none;">
                            <div class="sched-clock-clean-top">
                                <span class="sched-clock-clean-label">
                                    <span id="clock-pulse-faltas" class="clock-live-dot"></span>
                                    <span id="clock-label-faltas">PRÓXIMA EXECUÇÃO EM</span>
                                </span>
                                <span id="pct-rem-faltas" class="sched-rem-pill">Faltam 100%</span>
                            </div>
                            <div id="clock-digits-faltas" class="sched-clock-digits-clean">00:00:00</div>
                            <div class="sched-progress-track">
                                <div id="progress-bar-faltas" class="sched-progress-fill fill-blue" style="width: 0%;"></div>
                            </div>
                            <div id="pct-text-faltas" class="sched-pct-sub">Progresso: 0%</div>
                        </div>

                        <div id="info-sched-faltas" class="sched-meta">Execução manual</div>
                    </div>

                    <div class="etl-card-footer">
                        <button type="button" class="btn-etl-run btn-run-primary" onclick="dispararETL('faltas', this)">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar Agora</span>
                        </button>
                    </div>
                </div>

                <div class="etl-card">
                    <div class="etl-card-header">
                        <div class="etl-card-title-wrap">
                            <div class="etl-card-icon icon-amber">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                    <circle cx="9" cy="7" r="4"></circle>
                                    <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                                    <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                                </svg>
                            </div>
                            <div>
                                <h4>Estrutura &amp; Colaboradores</h4>
                                <span class="etl-card-sub">Setores, cargos e ativos</span>
                            </div>
                        </div>
                        <span id="badge-sched-estrutura" class="sched-badge sched-off">MANUAL</span>
                    </div>

                    <div class="sched-box">
                        <div class="sched-controls">
                            <div class="input-unit-wrap">
                                <input
                                    type="number"
                                    id="intervalo-estrutura"
                                    class="sched-input"
                                    value="24"
                                    min="0.1"
                                    step="0.5"
                                    placeholder="Ex: 24"
                                >
                                <span class="input-unit-suffix">horas</span>
                            </div>
                            <button type="button" id="btn-sched-estrutura" class="btn-etl-sched btn-sched-activate" onclick="alternarAgendamento('estrutura')">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <polyline points="12 6 12 12 16 14"></polyline>
                                </svg>
                                <span>Agendar</span>
                            </button>
                        </div>

                        <div id="clock-panel-estrutura" class="sched-clock-clean" style="display:none;">
                            <div class="sched-clock-clean-top">
                                <span class="sched-clock-clean-label">
                                    <span id="clock-pulse-estrutura" class="clock-live-dot dot-amber"></span>
                                    <span id="clock-label-estrutura">PRÓXIMA EXECUÇÃO EM</span>
                                </span>
                                <span id="pct-rem-estrutura" class="sched-rem-pill pill-amber">Faltam 100%</span>
                            </div>
                            <div id="clock-digits-estrutura" class="sched-clock-digits-clean">00:00:00</div>
                            <div class="sched-progress-track">
                                <div id="progress-bar-estrutura" class="sched-progress-fill fill-amber" style="width: 0%;"></div>
                            </div>
                            <div id="pct-text-estrutura" class="sched-pct-sub">Progresso: 0%</div>
                        </div>

                        <div id="info-sched-estrutura" class="sched-meta">Execução manual</div>
                    </div>

                    <div class="etl-card-footer">
                        <button type="button" class="btn-etl-run btn-run-amber" onclick="dispararETL('estrutura', this)">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar Agora</span>
                        </button>
                    </div>
                </div>

                <div class="etl-card">
                    <div class="etl-card-header">
                        <div class="etl-card-title-wrap">
                            <div class="etl-card-icon" style="background: rgba(16, 185, 129, 0.12); color: #059669;">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M22 12h-4l-3 9L9 3l-3 9H2"></path>
                                </svg>
                            </div>
                            <div>
                                <h4>Censo Internação MV</h4>
                                <span class="etl-card-sub">Planilha E:\Progress10\TEMP</span>
                            </div>
                        </div>
                        <span id="badge-sched-censo" class="sched-badge sched-off">MANUAL</span>
                    </div>

                    <div class="sched-box">
                        <div class="sched-controls">
                            <div class="input-unit-wrap">
                                <input
                                    type="number"
                                    id="intervalo-censo"
                                    class="sched-input"
                                    value="0.5"
                                    min="0.1"
                                    step="0.1"
                                    placeholder="Ex: 0.5"
                                >
                                <span class="input-unit-suffix">horas</span>
                            </div>
                            <button type="button" id="btn-sched-censo" class="btn-etl-sched btn-sched-activate" onclick="alternarAgendamento('censo')">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <polyline points="12 6 12 12 16 14"></polyline>
                                </svg>
                                <span>Agendar</span>
                            </button>
                        </div>

                        <div id="clock-panel-censo" class="sched-clock-clean" style="display:none;">
                            <div class="sched-clock-clean-top">
                                <span class="sched-clock-clean-label">
                                    <span id="clock-pulse-censo" class="clock-live-dot dot-running"></span>
                                    <span id="clock-label-censo">PRÓXIMA EXECUÇÃO EM</span>
                                </span>
                                <span id="pct-rem-censo" class="sched-rem-pill">Faltam 100%</span>
                            </div>
                            <div id="clock-digits-censo" class="sched-clock-digits-clean">00:00:00</div>
                            <div class="sched-progress-track">
                                <div id="progress-bar-censo" class="sched-progress-fill" style="width: 0%; background: linear-gradient(90deg, #059669, #34d399);"></div>
                            </div>
                            <div id="pct-text-censo" class="sched-pct-sub">Progresso: 0%</div>
                        </div>

                        <div id="info-sched-censo" class="sched-meta">Execução manual</div>
                    </div>

                    <div class="etl-card-footer">
                        <button type="button" class="btn-etl-run" style="background: #059669; color: #ffffff;" onclick="dispararETL('censo', this)">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar Agora</span>
                        </button>
                    </div>
                </div>
            </div>

            <div class="dev-console-wrap" style="margin-top: 20px;">
                <div class="dev-console-header">
                    <div class="dev-console-dots">
                        <span class="dot-red"></span>
                        <span class="dot-yellow"></span>
                        <span class="dot-green"></span>
                        <span class="dev-console-title">ETL &amp; SCHEDULER LOGS</span>
                    </div>
                    <div class="dev-console-actions">
                        <label class="term-autoscroll">
                            <input type="checkbox" id="chk-terminal-autoscroll" checked> Auto-scroll
                        </label>
                        <button type="button" class="btn-term" onclick="limparTerminalWeb()">
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="3 6 5 6 21 6"></polyline>
                                <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"></path>
                            </svg>
                            <span>Limpar</span>
                        </button>
                    </div>
                </div>
                <div id="terminal-output" class="dev-terminal-body" style="height: 260px;">
                    <div class="term-line term-info">[SISTEMA] Aguardando logs...</div>
                </div>
            </div>
        </div>

        <div id="sub-sql" class="etl-subview">
            <div class="sql-console-wrap">
                <div class="sql-console-header">
                    <div class="sql-header-left">
                        <span class="sql-readonly-badge">
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                                <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                            </svg>
                            <span>SELECT ONLY</span>
                        </span>
                        <span class="sql-hint-tip">Ctrl+Espaço: Sugestões • Ctrl+Enter: Executar</span>
                    </div>
                    <div class="sql-toolbar">
                        <button type="button" class="btn-etl-sched btn-sched-activate" onclick="atualizarSchemaSQL(true)" title="Recarregar tabelas e colunas do banco">
                            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="23 4 23 10 17 10"></polyline>
                                <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path>
                            </svg>
                            <span>Atualizar Tabelas</span>
                        </button>
                        <button type="button" class="btn-etl-sched btn-sched-activate" onclick="inserirExemploSQL()">
                            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="16 18 22 12 16 6"></polyline>
                                <polyline points="8 6 2 12 8 18"></polyline>
                            </svg>
                            <span>Exemplo</span>
                        </button>
                        <button type="button" id="btn-executar-sql" class="btn-etl-run btn-run-primary" onclick="executarComandoSQL()">
                            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar</span>
                        </button>
                    </div>
                </div>

                <div id="sql-tables-pills" class="sql-tables-pills" style="display: flex; flex-wrap: wrap; gap: 6px; align-items: center;"></div>

                <div class="sql-editor-box">
                    <textarea id="sql-editor"></textarea>
                </div>

                <div id="sql-feedback" class="sql-feedback" style="display:none;"></div>

                <div id="sql-result-wrap" class="sql-result-wrap" style="display:none;">
                    <table class="sql-result-table">
                        <thead id="sql-result-head"></thead>
                        <tbody id="sql-result-body"></tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</section>

<script src="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js)"></script>
<script src="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/sql/sql.min.js](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/sql/sql.min.js)"></script>
<script src="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/show-hint.min.js](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/show-hint.min.js)"></script>
<script src="[https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/sql-hint.min.js](https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/sql-hint.min.js)"></script>

<script>
    let ultimoLogIdTerminal = 0;
    let intervaloPollingBackend = null;
    let intervaloTickRelogio = null;
    let estadoAgendamentosCache = {};
    let sincroniaRelogioCliente = {};
    let sqlCodeMirrorEditor = null;
    let schemaTabelasCache = null;

    const TAREFAS_ETL_LISTA = ["faltas", "estrutura", "censo"];

    const SVG_CLOCK = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>`;
    const SVG_PAUSE = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="4" width="4" height="16"></rect><rect x="14" y="4" width="4" height="16"></rect></svg>`;

    function trocarSubAbaETL(idSubAba, btn) {
        document.querySelectorAll(".etl-subview").forEach(el => el.classList.remove("active"));
        document.querySelectorAll(".etl-subtab").forEach(el => el.classList.remove("active"));

        document.getElementById(idSubAba).classList.add("active");
        btn.classList.add("active");

        if (idSubAba === "sub-cargas") {
            const term = document.getElementById("terminal-output");
            if (term) term.scrollTop = term.scrollHeight;
        } else if (idSubAba === "sub-sql") {
            inicializarEditorSQLIntelliSense();
        }
    }

    function formatarHHMMSS(totalSeg) {
        const s = Math.max(0, Math.floor(totalSeg));
        const h = Math.floor(s / 3600);
        const m = Math.floor((s % 3600) / 60);
        const seg = s % 60;
        return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(seg).padStart(2, "0")}`;
    }

    function atualizarTickVisualRelogios() {
        const agoraMs = Date.now();

        TAREFAS_ETL_LISTA.forEach(task => {
            const sync = sincroniaRelogioCliente[task];
            const clockPanel = document.getElementById(`clock-panel-${task}`);
            const digitsEl = document.getElementById(`clock-digits-${task}`);
            const labelEl = document.getElementById(`clock-label-${task}`);
            const pulseEl = document.getElementById(`clock-pulse-${task}`);
            const progBar = document.getElementById(`progress-bar-${task}`);
            const pctText = document.getElementById(`pct-text-${task}`);
            const pctRem = document.getElementById(`pct-rem-${task}`);

            if (!sync || (!sync.ativo && !sync.executando)) {
                if (clockPanel) clockPanel.style.display = "none";
                return;
            }

            if (clockPanel) clockPanel.style.display = "flex";

            if (sync.executando) {
                const decorridoExec = Math.max(0, Math.floor((agoraMs - sync.execInicioMs) / 1000));
                if (labelEl) labelEl.innerText = "SINCRONIZANDO AGORA";
                if (digitsEl) {
                    digitsEl.innerText = formatarHHMMSS(decorridoExec);
                    digitsEl.classList.add("digits-running");
                }
                if (pulseEl) pulseEl.classList.add("dot-running");
                if (progBar) {
                    progBar.style.width = "100%";
                    progBar.classList.add("bar-indeterminate");
                }
                if (pctText) pctText.innerText = "Carga em andamento";
                if (pctRem) pctRem.innerText = "Processando";
                return;
            }

            if (digitsEl) digitsEl.classList.remove("digits-running");
            if (pulseEl && task !== "censo") pulseEl.classList.remove("dot-running");
            if (progBar) progBar.classList.remove("bar-indeterminate");
            if (labelEl) labelEl.innerText = "PRÓXIMA EXECUÇÃO EM";

            const restanteSeg = Math.max(0, (sync.alvoMs - agoraMs) / 1000);
            const totalSeg = Math.max(1, sync.intervaloHoras * 3600);
            const decorridoSeg = Math.max(0, totalSeg - restanteSeg);
            const pctConcluido = Math.min(100, Math.max(0, Math.round((decorridoSeg / totalSeg) * 100)));
            const pctFaltando = Math.max(0, 100 - pctConcluido);

            if (digitsEl) digitsEl.innerText = formatarHHMMSS(restanteSeg);
            if (progBar) progBar.style.width = `${pctConcluido}%`;
            if (pctText) pctText.innerText = `Progresso: ${pctConcluido}%`;
            if (pctRem) pctRem.innerText = `Faltam ${pctFaltando}%`;
        });
    }

    async function carregarStatusAgendamentos() {
        try {
            const res = await fetch("/api/etl/agendamentos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso || !d.agendamentos) return;

            estadoAgendamentosCache = d.agendamentos;
            const agoraClienteMs = Date.now();

            TAREFAS_ETL_LISTA.forEach(task => {
                const info = d.agendamentos[task];
                if (!info) return;

                const badge = document.getElementById(`badge-sched-${task}`);
                const btn = document.getElementById(`btn-sched-${task}`);
                const meta = document.getElementById(`info-sched-${task}`);
                const inp = document.getElementById(`intervalo-${task}`);
                if (!badge || !btn || !meta) return;

                sincroniaRelogioCliente[task] = {
                    ativo: Boolean(info.ativo),
                    executando: Boolean(info.executando),
                    intervaloHoras: Number(info.intervalo_horas || 1),
                    alvoMs: agoraClienteMs + (Number(info.tempo_restante_segundos || 0) * 1000),
                    execInicioMs: agoraClienteMs - (Number(info.executando_ha_segundos || 0) * 1000),
                };

                if (info.ativo) {
                    badge.className = "sched-badge sched-on";
                    badge.innerText = info.executando ? "RODANDO..." : `AUTO • ${info.intervalo_horas}h`;
                    btn.innerHTML = `${SVG_PAUSE}<span>Pausar</span>`;
                    btn.className = "btn-etl-sched btn-sched-stop";
                    if (inp && document.activeElement !== inp) {
                        inp.value = info.intervalo_horas;
                    }

                    if (info.executando) {
                        meta.innerHTML = `Executando rotina agendada...`
                            + (info.ultima_execucao ? ` • Última: ${info.ultima_execucao}` : "");
                    } else {
                        meta.innerHTML = `Horário alvo: <strong>${info.proxima_execucao || "--"}</strong>`
                            + (info.ultima_execucao ? ` • Última: ${info.ultima_execucao}` : "");
                    }
                } else {
                    badge.className = "sched-badge sched-off";
                    badge.innerText = info.executando ? "RODANDO..." : "MANUAL";
                    btn.innerHTML = `${SVG_CLOCK}<span>Agendar</span>`;
                    btn.className = "btn-etl-sched btn-sched-activate";
                    meta.innerHTML = info.ultima_execucao ? `Última execução: ${info.ultima_execucao}` : "Execução manual";
                }
            });

            atualizarTickVisualRelogios();
        } catch (_) {}
    }

    async function alternarAgendamento(taskName) {
        const atual = estadoAgendamentosCache[taskName];
        const estaAtivo = atual && atual.ativo;

        if (estaAtivo) {
            const res = await fetch(`/api/etl/agendamentos/${taskName}`, { method: "DELETE" });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
        } else {
            const valorRaw = document.getElementById(`intervalo-${taskName}`).value;
            const intervaloNum = parseFloat(String(valorRaw).replace(",", "."));
            if (isNaN(intervaloNum) || intervaloNum <= 0) {
                mostrarToast("Informe um intervalo válido em horas (ex: 0.5, 1, 2, 12).", true);
                return;
            }
            const res = await fetch(`/api/etl/agendamentos/${taskName}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ intervalo_horas: intervaloNum })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
        }
        await carregarStatusAgendamentos();
        await atualizarLogsTerminal();
    }

    async function atualizarLogsTerminal() {
        try {
            const res = await fetch(`/api/etl/terminal/logs?after_id=${ultimoLogIdTerminal}`, { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) return;

            const container = document.getElementById("terminal-output");
            if (!container) return;

            if (d.logs && d.logs.length > 0) {
                if (ultimoLogIdTerminal === 0) {
                    container.innerHTML = "";
                }
                d.logs.forEach(item => {
                    const div = document.createElement("div");
                    const classeNivel = item.nivel === "ERROR"
                        ? "term-error"
                        : item.nivel === "WARN"
                            ? "term-warn"
                            : item.nivel === "SUCCESS"
                                ? "term-success"
                                : "term-info";
                    div.className = `term-line ${classeNivel}`;
                    div.textContent = `[${item.ts}] [${item.origem}] ${item.mensagem}`;
                    container.appendChild(div);
                });
                ultimoLogIdTerminal = d.ultimo_id;

                if (document.getElementById("chk-terminal-autoscroll").checked) {
                    container.scrollTop = container.scrollHeight;
                }
            }
        } catch (_) {}
    }

    async function limparTerminalWeb() {
        await fetch("/api/etl/terminal/logs", { method: "DELETE" });
        ultimoLogIdTerminal = 0;
        const container = document.getElementById("terminal-output");
        if (container) container.innerHTML = "";
        await atualizarLogsTerminal();
    }

    async function atualizarSchemaSQL(notificar = false) {
        try {
            const res = await fetch("/api/etl/sql/schema", { cache: "no-store" });
            const d = await res.json();
            if (d.sucesso && d.tables) {
                schemaTabelasCache = d.tables;
                if (sqlCodeMirrorEditor) {
                    sqlCodeMirrorEditor.setOption("hintOptions", {
                        completeSingle: false,
                        tables: schemaTabelasCache
                    });
                }
                renderizarPilulasTabelas(schemaTabelasCache);
                if (notificar && typeof mostrarToast === "function") {
                    mostrarToast(`Schema atualizado (${Object.keys(schemaTabelasCache).length} tabelas carregadas).`);
                }
            }
        } catch (_) {}
    }

    async function inicializarEditorSQLIntelliSense() {
        if (!sqlCodeMirrorEditor && typeof CodeMirror !== "undefined") {
            const textarea = document.getElementById("sql-editor");
            sqlCodeMirrorEditor = CodeMirror.fromTextArea(textarea, {
                mode: "text/x-pgsql",
                theme: "material-darker",
                lineNumbers: true,
                matchBrackets: true,
                indentWithTabs: false,
                tabSize: 2,
                extraKeys: {
                    "Ctrl-Space": "autocomplete",
                    "Ctrl-Enter": () => executarComandoSQL(),
                    "Cmd-Enter": () => executarComandoSQL()
                },
                hintOptions: {
                    completeSingle: false,
                    tables: {}
                }
            });

            sqlCodeMirrorEditor.on("inputRead", function (cm, change) {
                if (change.origin !== "+input") return;
                if (/[a-zA-Z_.]/.test(change.text[0])) {
                    cm.showHint({ completeSingle: false });
                }
            });
        }

        await atualizarSchemaSQL(false);

        if (sqlCodeMirrorEditor) {
            setTimeout(() => sqlCodeMirrorEditor.refresh(), 50);
        }
    }

    function renderizarPilulasTabelas(tablesMap) {
        const wrap = document.getElementById("sql-tables-pills");
        if (!wrap || !tablesMap) return;

        const nomesOrdenados = Object.keys(tablesMap).sort((a, b) => a.localeCompare(b));
        if (!nomesOrdenados.length) {
            wrap.innerHTML = "";
            return;
        }

        wrap.innerHTML = nomesOrdenados.map(tbl => {
            const cols = tablesMap[tbl] || [];
            const titleCols = cols.length ? `Colunas (${cols.length}): ${cols.join(", ")}` : tbl;
            return `<button type="button" class="sql-table-pill" title="${titleCols}" onclick="inserirSelectTabela('${tbl}')">${tbl}</button>`;
        }).join("");
    }

    function inserirSelectTabela(nomeTabela) {
        const query = `SELECT * FROM ${nomeTabela} LIMIT 50;`;
        if (sqlCodeMirrorEditor) {
            sqlCodeMirrorEditor.setValue(query);
            sqlCodeMirrorEditor.focus();
        } else {
            document.getElementById("sql-editor").value = query;
        }
    }

    function iniciarMonitoramentoETL() {
        carregarStatusAgendamentos();
        atualizarLogsTerminal();

        if (!intervaloTickRelogio) {
            intervaloTickRelogio = setInterval(() => {
                const abaEtl = document.getElementById("aba-etl");
                if (abaEtl && abaEtl.classList.contains("active")) {
                    atualizarTickVisualRelogios();
                }
            }, 1000);
        }

        if (!intervaloPollingBackend) {
            intervaloPollingBackend = setInterval(() => {
                const abaEtl = document.getElementById("aba-etl");
                if (abaEtl && abaEtl.classList.contains("active")) {
                    carregarStatusAgendamentos();
                    atualizarLogsTerminal();
                }
            }, 2500);
        }
    }

    async function dispararETL(tipo, btn) {
        btn.disabled = true;
        btn.classList.add("is-loading");
        const htmlOriginal = btn.innerHTML;
        btn.innerHTML = `<span>Executando...</span>`;

        try {
            const res = await fetch("/api/etl/executar", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ tipo })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            await atualizarLogsTerminal();
            await carregarStatusAgendamentos();
            if (d.sucesso) {
                atualizarSchemaSQL(false);
                if (typeof carregarFaltas === "function") carregarFaltas();
                if (typeof carregarMetricasRoot === "function") carregarMetricasRoot();
            }
        } catch (e) {
            mostrarToast("Erro ao comunicar com o servidor durante o ETL.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerHTML = htmlOriginal;
        }
    }

    function inserirExemploSQL() {
        const exemplo = "SELECT nome_unidade, qtd_internacao, atualizado_em\nFROM censo_internacao_unidades\nORDER BY qtd_internacao DESC;";
        if (sqlCodeMirrorEditor) {
            sqlCodeMirrorEditor.setValue(exemplo);
            sqlCodeMirrorEditor.focus();
        } else {
            document.getElementById("sql-editor").value = exemplo;
        }
    }

    async function executarComandoSQL() {
        const sql = (sqlCodeMirrorEditor ? sqlCodeMirrorEditor.getValue() : document.getElementById("sql-editor").value).trim();
        const btn = document.getElementById("btn-executar-sql");
        const htmlOriginal = btn.innerHTML;
        const feedback = document.getElementById("sql-feedback");
        const resultWrap = document.getElementById("sql-result-wrap");
        const thead = document.getElementById("sql-result-head");
        const tbody = document.getElementById("sql-result-body");

        if (!sql) {
            mostrarToast("Informe uma consulta SELECT.", true);
            return;
        }

        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerHTML = `<span>Executando...</span>`;
        feedback.style.display = "none";
        resultWrap.style.display = "none";

        try {
            const res = await fetch("/api/etl/sql/executar", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ sql })
            });
            const d = await res.json();

            feedback.style.display = "block";
            feedback.className = `sql-feedback ${d.sucesso ? "sql-ok" : "sql-err"}`;
            feedback.innerText = d.mensagem;

            if (d.sucesso && d.colunas && d.colunas.length > 0) {
                thead.innerHTML = "<tr>" + d.colunas.map(c => `<th>${c}</th>`).join("") + "</tr>";
                tbody.innerHTML = d.linhas.map(row =>
                    "<tr>" + row.map(cell => `<td>${cell === null ? '<span style="color:#94a3b8;">NULL</span>' : String(cell)}</td>`).join("") + "</tr>"
                ).join("");
                resultWrap.style.display = "block";
            }
        } catch (err) {
            feedback.style.display = "block";
            feedback.className = "sql-feedback sql-err";
            feedback.innerText = "Falha de comunicação ao executar consulta.";
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerHTML = htmlOriginal;
        }
    }
</script>
```

### Arquivo: `app/views/html/login.html`
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Análise de Hora Extra | FUNFARME</title>
    <script>
        if (window.top !== window.self) {
            window.top.location.href = window.location.href;
        }
    </script>
    <style>
        :root {
            --funfarme-blue: #1e3a8a;
            --funfarme-blue-dark: #172554;
            --funfarme-blue-hover: #1d4ed8;
            --accent: #0284c7;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border-color: #cbd5e1;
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
            background: linear-gradient(145deg, #1e3a8a 0%, #172554 100%);
            background-image:
                radial-gradient(circle at 18% 15%, rgba(56, 189, 248, 0.18), transparent 44%),
                radial-gradient(circle at 85% 85%, rgba(2, 132, 199, 0.20), transparent 46%),
                linear-gradient(145deg, #1e3a8a 0%, #172554 100%);
            color: var(--text-main);
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            min-height: 100dvh;
            padding: 20px;
        }

        .login-wrapper {
            display: flex;
            flex-direction: column;
            align-items: center;
            width: 100%;
            max-width: 410px;
        }

        .logo-funfarme-external {
            width: 100%;
            max-width: 340px;
            height: auto;
            object-fit: contain;
            margin-bottom: 22px;
            filter: brightness(0) invert(1) drop-shadow(0 4px 12px rgba(0, 0, 0, 0.25));
            display: block;
            transition: transform 0.2s ease;
        }

        .logo-funfarme-external:hover {
            transform: scale(1.02);
        }

        @media (max-width: 480px) {
            .logo-funfarme-external {
                max-width: 220px;
                margin-bottom: 16px;
            }

            .login-card {
                padding: 26px 20px;
            }
        }

        .login-card {
            width: 100%;
            background: rgba(255, 255, 255, 0.97);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.4);
            border-radius: 20px;
            padding: 32px 28px;
            box-shadow: 0 24px 48px rgba(2, 6, 23, 0.42);
        }

        .login-header {
            text-align: center;
            margin-bottom: 24px;
        }

        .login-icon-box {
            width: 48px;
            height: 48px;
            border-radius: 14px;
            background: linear-gradient(135deg, #1e3a8a, #0284c7);
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 12px auto;
            box-shadow: 0 8px 18px rgba(30, 58, 138, 0.26);
        }

        .login-header h2 {
            font-size: 1.28rem;
            font-weight: 800;
            color: var(--funfarme-blue);
            letter-spacing: -0.3px;
            margin-bottom: 4px;
        }

        .login-header p {
            font-size: 0.83rem;
            color: var(--text-muted);
        }

        .form-group {
            margin-bottom: 16px;
        }

        .form-group label {
            display: block;
            font-size: 0.79rem;
            color: #334155;
            margin-bottom: 6px;
            font-weight: 700;
        }

        .input-wrap {
            position: relative;
            display: flex;
            align-items: center;
        }

        .form-group input {
            width: 100%;
            min-height: 44px;
            padding: 11px 14px;
            border-radius: 11px;
            border: 1px solid var(--border-color);
            background: #ffffff;
            color: var(--text-main);
            font-size: 0.92rem;
            outline: none;
            transition: border-color 0.18s ease, box-shadow 0.18s ease;
        }

        .input-wrap input {
            padding-right: 44px;
        }

        .form-group input:hover {
            border-color: #94a3b8;
        }

        .form-group input:focus {
            border-color: var(--funfarme-blue-hover);
            box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.16);
        }

        .toggle-pass {
            position: absolute;
            right: 8px;
            width: 34px;
            height: 34px;
            background: transparent;
            border: none;
            border-radius: 8px;
            color: var(--text-muted);
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: background-color 0.15s ease, color 0.15s ease;
        }

        .toggle-pass:hover {
            background: #f1f5f9;
            color: var(--funfarme-blue);
        }

        .toggle-pass:focus-visible,
        .btn-login:focus-visible,
        .first-access-box a:focus-visible {
            outline: 3px solid rgba(2, 132, 199, 0.45);
            outline-offset: 2px;
        }

        .btn-login {
            width: 100%;
            min-height: 46px;
            padding: 12px 16px;
            background: linear-gradient(135deg, #1e3a8a, #1d4ed8);
            color: #ffffff;
            border: none;
            border-radius: 11px;
            font-weight: 700;
            font-size: 0.94rem;
            cursor: pointer;
            box-shadow: 0 6px 18px rgba(30, 58, 138, 0.28);
            transition: transform 0.15s ease, box-shadow 0.2s ease, opacity 0.2s ease;
            margin-top: 6px;
        }

        .btn-login:hover:not(:disabled) {
            transform: translateY(-1px);
            box-shadow: 0 10px 24px rgba(30, 58, 138, 0.36);
        }

        .btn-login:active:not(:disabled) {
            transform: translateY(0);
        }

        .btn-login:disabled {
            opacity: 0.7;
            cursor: not-allowed;
            transform: none;
        }

        .alert {
            padding: 11px 13px;
            border-radius: 11px;
            font-size: 0.82rem;
            font-weight: 600;
            text-align: center;
            margin-top: 14px;
            display: none;
            line-height: 1.42;
        }

        .alert-danger {
            background: #fef2f2;
            color: #b91c1c;
            border: 1px solid #fecaca;
        }

        .alert-warning {
            background: #fffbeb;
            color: #92400e;
            border: 1px solid #fde68a;
            margin-top: 0;
            margin-bottom: 16px;
        }

        .first-access-box {
            text-align: center;
            margin-top: 20px;
            padding-top: 16px;
            border-top: 1px solid #e2e8f0;
            font-size: 0.82rem;
            color: var(--text-muted);
        }

        .first-access-box a {
            color: var(--funfarme-blue);
            text-decoration: none;
            font-weight: 700;
            border-radius: 4px;
        }

        .first-access-box a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="login-wrapper">
        <img src="/logo-funfarme" alt="Logo FUNFARME" class="logo-funfarme-external">

        <div class="login-card">
            <div class="login-header">
                <div class="login-icon-box" aria-hidden="true">
                    <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                        <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                    </svg>
                </div>
                <h2>Análise de Hora Extra</h2>
                <p>Informe seu crachá e senha para acessar</p>
            </div>

            <div id="alert-session" class="alert alert-warning" role="alert"></div>

            <form id="form-login">
                <div class="form-group">
                    <label for="cracha">Crachá</label>
                    <input
                        type="text"
                        id="cracha"
                        inputmode="numeric"
                        required
                        placeholder="Digite seu número de crachá"
                        autocomplete="username"
                        oninput="limparErroLogin()"
                        onblur="this.value = this.value.replace(/\s+/g, '').trim()"
                    />
                </div>

                <div class="form-group">
                    <label for="senha">Senha</label>
                    <div class="input-wrap">
                        <input
                            type="password"
                            id="senha"
                            required
                            placeholder="••••••••"
                            autocomplete="current-password"
                            oninput="limparErroLogin()"
                        />
                        <button type="button" class="toggle-pass" onclick="alternarVisibilidadeLogin()" title="Mostrar ou ocultar senha" aria-label="Mostrar ou ocultar senha">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                                <circle cx="12" cy="12" r="3"></circle>
                            </svg>
                        </button>
                    </div>
                </div>

                <button type="submit" class="btn-login">Entrar no Sistema</button>
            </form>

            <div id="alert-error" class="alert alert-danger" role="alert" aria-live="polite"></div>

            <div class="first-access-box">
                Recebeu um convite do RH? <a href="/primeiro-acesso">Ativar primeiro acesso</a>
            </div>
        </div>
    </div>

    <script>
        (function verificarMotivoDesconexao() {
            const params = new URLSearchParams(window.location.search);
            const motivo = params.get("motivo");
            if (!motivo) return;

            const mensagens = {
                outro_dispositivo: "Sua conta foi conectada em outro dispositivo. Esta sessão foi encerrada por segurança.",
                inatividade: "Sua sessão foi encerrada após 30 minutos de inatividade. Faça login novamente.",
                bloqueado: "Seu acesso foi desativado. Contate o RH."
            };

            const box = document.getElementById("alert-session");
            if (mensagens[motivo]) {
                box.innerText = mensagens[motivo];
                box.style.display = "block";
            }

            window.history.replaceState({}, document.title, window.location.pathname);
        })();

        function alternarVisibilidadeLogin() {
            const input = document.getElementById("senha");
            if (!input) return;
            input.type = input.type === "password" ? "text" : "password";
        }

        function limparErroLogin() {
            const alertBox = document.getElementById("alert-error");
            if (alertBox && alertBox.style.display === "block") {
                alertBox.style.display = "none";
            }
        }

        document.getElementById("form-login").addEventListener("submit", async (e) => {
            e.preventDefault();
            const btnSubmit = e.target.querySelector(".btn-login");
            if (btnSubmit.disabled) return;

            const cracha = document.getElementById("cracha").value.replace(/\s+/g, "").trim();
            const senha = document.getElementById("senha").value;
            const alertBox = document.getElementById("alert-error");
            const sessionBox = document.getElementById("alert-session");

            alertBox.style.display = "none";
            sessionBox.style.display = "none";
            btnSubmit.disabled = true;
            btnSubmit.innerText = "Autenticando...";

            try {
                const res = await fetch("/api/login", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ cracha, senha })
                });

                const data = await res.json();

                if (res.ok && data.sucesso) {
                    btnSubmit.innerText = "Acessando...";
                    window.top.location.href = "/";
                } else {
                    alertBox.innerText = data.mensagem || "Erro ao efetuar login.";
                    alertBox.style.display = "block";
                    btnSubmit.disabled = false;
                    btnSubmit.innerText = "Entrar no Sistema";
                }
            } catch (err) {
                alertBox.innerText = "Erro na conexão com o servidor.";
                alertBox.style.display = "block";
                btnSubmit.disabled = false;
                btnSubmit.innerText = "Entrar no Sistema";
            }
        });
    </script>
</body>
</html>
```

### Arquivo: `app/views/html/mapa_assistencial.html`
```html
<section id="aba-mapa-assistencial" class="tab-content">
    <div class="mapa-toolbar-premium">
        <div class="mapa-header-row">
            <div>
                <h2 class="panel-title" id="mapa-titulo-principal" style="margin-bottom: 3px;">
                    {{ 'Mapa Assistencial • Monitoramento Executivo' if tem_perm('mapa_executivo') else 'Integrada • Mapa Assistencial' }}
                </h2>
                <div style="font-size: 0.78rem; color: #64748b;" id="mapa-subtitulo-sync">
                    Cruzamento em tempo real: Censo Hospitalar × Programação Assistencial
                </div>
            </div>

            {% if tem_perm('mapa_executivo') or tem_perm('historico_ocorrencias') %}
            <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;" id="mapa-header-actions-exec">
                {% if tem_perm('historico_ocorrencias') %}
                <button type="button" class="btn btn-outline btn-sm" onclick="abrirHistoricoOcorrenciasMapa()">
                    Histórico de Ocorrência
                </button>
                {% endif %}
                {% if tem_perm('mapa_executivo') %}
                <div class="mapa-view-switcher" id="mapa-view-switcher-wrap" role="group" aria-label="Modo de visualização">
                    <button type="button" class="mapa-view-btn active" data-view="PREDIO" onclick="alternarModoVisualizacaoMapa('PREDIO', this)">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="4" y="2" width="16" height="20" rx="2"></rect>
                            <line x1="9" y1="6" x2="9.01" y2="6"></line>
                            <line x1="15" y1="6" x2="15.01" y2="6"></line>
                            <line x1="9" y1="10" x2="9.01" y2="10"></line>
                            <line x1="15" y1="10" x2="15.01" y2="10"></line>
                            <line x1="9" y1="14" x2="9.01" y2="14"></line>
                            <line x1="15" y1="14" x2="15.01" y2="14"></line>
                        </svg>
                        <span>Estrutura por Andar</span>
                    </button>
                    <button type="button" class="mapa-view-btn" data-view="MATRIZ" onclick="alternarModoVisualizacaoMapa('MATRIZ', this)">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="7" height="7" rx="1.5"></rect>
                            <rect x="14" y="3" width="7" height="7" rx="1.5"></rect>
                            <rect x="14" y="14" width="7" height="7" rx="1.5"></rect>
                            <rect x="3" y="14" width="7" height="7" rx="1.5"></rect>
                        </svg>
                        <span>Matriz de Criticidade</span>
                    </button>
                </div>
                {% endif %}
            </div>
            {% endif %}
        </div>

        {% if tem_perm('mapa_executivo') %}
        <div id="mapa-indice-pills-executivo" style="display:flex; flex-wrap:wrap; align-items:center; gap:8px; padding:8px 12px; border-radius:12px; background:#f1f5f9; border:1px solid #dbe4f0; font-size:0.74rem; font-weight:700;">
            <span style="color:#475569; text-transform:uppercase; letter-spacing:0.04em; margin-right:4px;">Criticidade (Pac / Colab):</span>

            <button type="button" class="mapa-indice-pill" data-faixa="BAIXO" onclick="toggleFiltroPillMapa('BAIXO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#dcfce7; color:#15803d; border:1.5px solid #86efac; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#16a34a;"></span>
                <span>Risco Baixo (≤ 6)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="MEDIO" onclick="toggleFiltroPillMapa('MEDIO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#fef3c7; color:#b45309; border:1.5px solid #fcd34d; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#f59e0b;"></span>
                <span>Risco Médio (&gt; 6 e &lt; 8)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="ALTO" onclick="toggleFiltroPillMapa('ALTO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#fee2e2; color:#b91c1c; border:1.5px solid #fca5a5; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#dc2626;"></span>
                <span>Risco Alto (≥ 8)</span>
            </button>

            <button type="button" class="btn-limpar-filtro-indice-js" onclick="limparFiltroPillMapa()"
                style="display:none; align-items:center; gap:4px; padding:5px 11px; border-radius:999px; background:#334155; color:#ffffff; border:none; cursor:pointer; font-weight:700; font-size:0.72rem; margin-left:auto;">
                <span>× Limpar filtro</span>
            </button>
        </div>
        {% endif %}

        {% if tem_perm('mapa_integrada') %}
        <div id="mapa-indice-pills-integrada" {% if tem_perm('mapa_executivo') %}hidden{% endif %} style="display:flex; flex-wrap:wrap; align-items:center; gap:8px; padding:8px 12px; border-radius:12px; background:#f1f5f9; border:1px solid #dbe4f0; font-size:0.74rem; font-weight:700;">
            <span style="color:#475569; text-transform:uppercase; letter-spacing:0.04em; margin-right:4px;">Índice Leitos / Colaborador:</span>

            <button type="button" class="mapa-indice-pill" data-faixa="BAIXO" onclick="toggleFiltroPillMapa('BAIXO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#dcfce7; color:#15803d; border:1.5px solid #86efac; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#16a34a;"></span>
                <span>Sobra (&lt; 5,5)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="ADEQUADO" onclick="toggleFiltroPillMapa('ADEQUADO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#dbeafe; color:#1d4ed8; border:1.5px solid #93c5fd; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#2563eb;"></span>
                <span>Adequado (5,5 até 6)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="MEDIO" onclick="toggleFiltroPillMapa('MEDIO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#fef3c7; color:#c2410c; border:1.5px solid #fcd34d; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#ea580c;"></span>
                <span>Sem sobra (&gt; 6 até 6,5)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="ALTO" onclick="toggleFiltroPillMapa('ALTO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:5px 12px; border-radius:999px; background:#fee2e2; color:#b91c1c; border:1.5px solid #fca5a5; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#dc2626;"></span>
                <span>Déficit (&gt; 6,5)</span>
            </button>

            <button type="button" class="btn-limpar-filtro-indice-js" onclick="limparFiltroPillMapa()"
                style="display:none; align-items:center; gap:4px; padding:5px 11px; border-radius:999px; background:#334155; color:#ffffff; border:none; cursor:pointer; font-weight:700; font-size:0.72rem; margin-left:auto;">
                <span>× Limpar filtro</span>
            </button>
        </div>
        {% endif %}

        <div class="mapa-filtros-premium-bar">
            <div class="mapa-filter-pill-group" role="group" aria-label="Complexo">
                <button type="button" class="mapa-comp-btn active" data-comp="HB" onclick="selecionarComplexoMapa('HB', this)">Hospital de Base (HB)</button>
                <button type="button" class="mapa-comp-btn" data-comp="HCM" onclick="selecionarComplexoMapa('HCM', this)">HCM</button>
                <button type="button" class="mapa-comp-btn" data-comp="TODOS" onclick="selecionarComplexoMapa('TODOS', this)">Todos</button>
            </div>

            <div class="mapa-filtros-controls">
                <select id="mapa-filtro-grupo-select" class="mapa-premium-select" onchange="aoMudarSelectGrupoKanban(this.value)" title="Filtrar por Agrupamento Assistencial (Kanban)">
                    <option value="TODOS" selected>Setores: Todos</option>
                </select>

                {% if tem_perm('mapa_executivo') %}
                <select id="mapa-filtro-indicador" class="mapa-premium-select" onchange="aoMudarSelectIndicadorMapa(this.value)" title="Modo de exibição dos indicadores nos cartões">
                    <option value="AMBOS" selected>Exibir: Ocupação + Criticidade</option>
                    <option value="CRITICIDADE">Exibir: Apenas Criticidade (Pac/Colab)</option>
                    <option value="OCUPACAO">Exibir: Apenas Ocupação (%)</option>
                    <option value="CRITICIDADE_75">Exibir: Criticidade &gt; 75% Ocupação</option>
                </select>
                {% endif %}

                <div class="mapa-input-icon-wrap">
                    <input type="date" id="mapa-filtro-data" class="mapa-premium-input" onchange="carregarMapaAssistencial()" title="Data de referência">
                </div>

                <div class="mapa-input-icon-wrap">
                    <select id="mapa-filtro-turno" class="mapa-premium-select" onchange="carregarMapaAssistencial()" title="Turno">
                        <option value="DIURNO" selected>Turno Diurno</option>
                        <option value="NOTURNO">Turno Noturno</option>
                    </select>
                </div>

                <div class="mapa-input-icon-wrap mapa-search-wrap">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                        <circle cx="11" cy="11" r="8"></circle>
                        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                    </svg>
                    <input type="text" id="mapa-filtro-busca" class="mapa-premium-search" placeholder="Filtrar unidade..." oninput="renderizarVisualizacaoMapa()">
                </div>

                <button type="button" id="btn-mapa-atualizar" class="mapa-btn-refresh" onclick="carregarMapaAssistencial()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                        <polyline points="23 4 23 10 17 10"></polyline>
                        <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path>
                    </svg>
                    <span>Atualizar</span>
                </button>
            </div>
        </div>
    </div>

    <div id="mapa-predios-container">
        <div class="matriz-dots-grid">
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
        </div>
    </div>
</section>

<div id="modal-detalhe-unidade-mapa" class="modal-backdrop" onclick="fecharModalUnidadeMapa()">
    <div class="modal-card" style="max-width: 630px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="mu-titulo">--</h3>
                <div class="modal-info" id="mu-subtitulo">--</div>
            </div>
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                {% if tem_perm('mapa_registrar_ocorrencia') %}
                <button type="button" class="btn btn-primary btn-sm" onclick="abrirModalRegistroOcorrenciaMapa()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                        <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                    </svg>
                    <span>Registro de Ocorrência</span>
                </button>
                {% endif %}
                {% if tem_perm('mapa_integrada') %}
                <button type="button" id="btn-mu-remanejamento-integrada" class="btn btn-primary btn-sm" onclick="abrirModalRemanejamentoIntegrada()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                        <polyline points="17 1 21 5 17 9"></polyline>
                        <path d="M3 11V9a4 4 0 0 1 4-4h14"></path>
                        <polyline points="7 23 3 19 7 15"></polyline>
                        <path d="M21 13v2a4 4 0 0 1-4 4H3"></path>
                    </svg>
                    <span>Emprestar / Receber Colaborador</span>
                </button>
                {% endif %}
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalUnidadeMapa()">Fechar</button>
            </div>
        </div>

        <div class="modal-body-scroll" id="mu-conteudo"></div>
    </div>
</div>

{% if tem_perm('mapa_integrada') %}
<div id="modal-remanejamento-integrada" class="modal-backdrop modal-top" onclick="fecharModalRemanejamentoIntegrada()">
    <div class="modal-card" style="max-width: 540px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3>Emprestar / Receber Colaborador</h3>
                <div class="modal-info" id="rem-int-subtitulo">--</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalRemanejamentoIntegrada()">Fechar</button>
        </div>

        <form id="form-remanejamento-integrada" onsubmit="salvarRemanejamentoIntegrada(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:10px;">
                    Tipo de Movimentação *
                </div>
                <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                    <label class="ro-radio-row">
                        <input type="radio" name="rem_int_tipo" value="EMPRESTIMO" checked onchange="aoMudarTipoRemanejamentoIntegrada()">
                        <div>
                            <strong style="display:block; color:#b91c1c;">Emprestar (-)</strong>
                            <span style="font-size:0.72rem; color:#64748b; font-weight:600;">Retira desta unidade e envia</span>
                        </div>
                    </label>
                    <label class="ro-radio-row">
                        <input type="radio" name="rem_int_tipo" value="RECEBIMENTO" onchange="aoMudarTipoRemanejamentoIntegrada()">
                        <div>
                            <strong style="display:block; color:#047857;">Receber (+)</strong>
                            <span style="font-size:0.72rem; color:#64748b; font-weight:600;">Adiciona nesta unidade</span>
                        </div>
                    </label>
                </div>
            </div>

            <div style="display:grid; grid-template-columns: 1fr 2fr; gap:12px;">
                <div class="field-group" style="margin:0;">
                    <label for="rem-int-qtd">Quantidade *</label>
                    <input type="number" id="rem-int-qtd" class="input-control" min="1" max="15" value="1" required>
                </div>

                <div class="field-group" style="margin:0;">
                    <label id="lbl-rem-int-contraparte" for="rem-int-contraparte">Unidade de Destino *</label>
                    <select id="rem-int-contraparte" class="select-control" required>
                        <option value="">Selecione a unidade...</option>
                    </select>
                </div>
            </div>

            <div class="field-group" style="margin:0;">
                <label for="rem-int-justificativa-sel">Justificativa *</label>
                <select id="rem-int-justificativa-sel" class="select-control" onchange="aoMudarJustificativaRemIntegrada()" required></select>
            </div>

            <div id="rem-int-outro-wrap" class="field-group" style="display:none; margin:0;">
                <label for="rem-int-justificativa-outro">Descreva o motivo (mínimo 5 caracteres) *</label>
                <textarea id="rem-int-justificativa-outro" class="textarea-control" style="min-height:70px;" placeholder="Informe o motivo da movimentação..."></textarea>
            </div>

            <div style="background:#eff6ff; border:1px solid #bfdbfe; border-radius:10px; padding:10px 12px; font-size:0.78rem; color:#1e40af; line-height:1.45;">
                <strong>Sincronização automática:</strong> O sistema atualizará imediatamente o quadro efetivo e os relatórios de Programação Assistencial de ambas as unidades envolvidas.
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalRemanejamentoIntegrada()">Cancelar</button>
                <button type="submit" id="btn-salvar-rem-integrada" class="btn btn-success">Confirmar Movimentação</button>
            </div>
        </form>
    </div>
</div>
{% endif %}

{% if tem_perm('mapa_registrar_ocorrencia') %}
<div id="modal-registro-ocorrencia-mapa" class="modal-backdrop modal-top" onclick="fecharModalRegistroOcorrenciaMapa()">
    <div class="modal-card" style="max-width: 580px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3>Registro de Ocorrência</h3>
                <div class="modal-info" id="ro-subtitulo">--</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalRegistroOcorrenciaMapa()">Fechar</button>
        </div>

        <form id="form-registro-ocorrencia-mapa" onsubmit="salvarRegistroOcorrenciaMapa(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:16px;">
            <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:10px;">
                    Tipo de Ocorrência *
                </div>
                <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                    <label class="ro-radio-row">
                        <input type="radio" name="ro_categoria_tipo" id="ro-cat-assistencial" value="ASSISTENCIAL" onchange="aoMudarCategoriaOcorrenciaMapa()">
                        <span>Ocorrência Assistencial</span>
                    </label>
                    <label class="ro-radio-row">
                        <input type="radio" name="ro_categoria_tipo" id="ro-cat-administrativa" value="ADMINISTRATIVA" onchange="aoMudarCategoriaOcorrenciaMapa()">
                        <span>Ocorrência Administrativa</span>
                    </label>
                </div>
            </div>

            <div id="ro-bloco-assistencial" style="display:none; background:#f0fdf4; border:1.5px solid #86efac; border-radius:14px; padding:14px 16px;">
                <label for="ro-relato-assistencial" style="display:block; font-size:0.84rem; font-weight:800; color:#065f46; margin-bottom:4px;">
                    Relato da Ocorrência Assistencial no Centro de Custo *
                </label>
                <div style="font-size:0.74rem; color:#047857; margin-bottom:10px;">
                    Cada registro é salvo separadamente ao longo do dia sem sobrescrever ocorrências anteriores.
                </div>
                <textarea
                    id="ro-relato-assistencial"
                    class="textarea-control"
                    style="min-height:96px; background:#ffffff;"
                    placeholder="Descreva o que ocorreu neste Centro de Custo..."
                ></textarea>
            </div>

            <div id="ro-bloco-administrativa" style="display:none; flex-direction:column; gap:14px;">
                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:4px;">
                        Ocorrências *
                    </div>
                    <div style="font-size:0.74rem; color:#64748b; margin-bottom:10px;">
                        Selecione uma ou ambas as opções caso a ocorrência se enquadre nos dois casos
                    </div>

                    <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                        <label class="ro-check-card">
                            <input type="checkbox" id="ro-chk-ausencia">
                            <span>Ausência</span>
                        </label>
                        <label class="ro-check-card">
                            <input type="checkbox" id="ro-chk-cancelamento">
                            <span>Cancelamento de empréstimo</span>
                        </label>
                    </div>
                </div>

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:10px;">
                        Condutas *
                    </div>
                    <div id="ro-lista-condutas-dinamica" style="display:flex; flex-direction:column; gap:8px;"></div>
                </div>
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalRegistroOcorrenciaMapa()">Cancelar</button>
                <button type="submit" id="btn-salvar-ro-mapa" class="btn btn-success">Salvar Ocorrência</button>
            </div>
        </form>
    </div>
</div>
{% endif %}

<script>
    let mapaAssistencialData = null;
    let complexoSelecionadoMapa = "HB";
    let grupoAssistencialAtivo = "TODOS";
    let GRUPOS_CC_MAPA = {};
    let modoVisualizacaoMapa = "PREDIO";
    let focoMetricaMapa = "AMBOS";
    let filtroPillAtivo = "TODOS";
    let unidadesMapaIndex = new Map();
    let unidadeModalAtual = null;

    function _normMapa(valor) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(valor);
        }
        return String(valor || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _getModoMapaAtual() {
        if (window.MODO_MAPA_ASSISTENCIAL_ATIVO === "INTEGRADA" && temPermissaoUI("mapa_integrada")) {
            return "INTEGRADA";
        }
        if (window.MODO_MAPA_ASSISTENCIAL_ATIVO === "EXECUTIVO" && temPermissaoUI("mapa_executivo")) {
            return "EXECUTIVO";
        }
        return temPermissaoUI("mapa_executivo") ? "EXECUTIVO" : "INTEGRADA";
    }

    function _isModoIntegradaAtivo() {
        return _getModoMapaAtual() === "INTEGRADA";
    }

    function _sincronizarInterfaceModoMapa() {
        const isInt = _isModoIntegradaAtivo();

        const tituloEl = document.getElementById("mapa-titulo-principal");
        if (tituloEl) {
            tituloEl.innerText = isInt
                ? "Integrada • Mapa Assistencial"
                : "Mapa Assistencial • Monitoramento Executivo";
        }

        const pillsExec = document.getElementById("mapa-indice-pills-executivo");
        const pillsInt = document.getElementById("mapa-indice-pills-integrada");
        if (pillsExec) {
            pillsExec.hidden = isInt;
            pillsExec.style.display = isInt ? "none" : "flex";
        }
        if (pillsInt) {
            pillsInt.hidden = !isInt;
            pillsInt.style.display = isInt ? "flex" : "none";
        }

        const switcherWrap = document.getElementById("mapa-view-switcher-wrap");
        if (switcherWrap) switcherWrap.style.display = isInt ? "none" : "flex";

        const selInd = document.getElementById("mapa-filtro-indicador");
        if (selInd) selInd.style.display = isInt ? "none" : "inline-block";

        if (isInt) {
            modoVisualizacaoMapa = "PREDIO";
        }
    }

    const JUSTIFICATIVAS_INT_EMP = [
        "Sobra de colaborador",
        "Redução de ocupação",
        "Remanejamento solicitado pela coordenação",
        "Outro"
    ];

    const JUSTIFICATIVAS_INT_REC = [
        "Ausência de colaborador",
        "Licença médica de até 15 dias",
        "Licença médica superior a 15 dias",
        "Aumento da demanda do setor",
        "Outro"
    ];

    const PESO_ALERTA = {
        ALTO: 1,
        MEDIO: 2,
        ADEQUADO: 3,
        BAIXO: 4,
        PENDENTE: 5
    };

    const ESTILO_PILL_INDICE = {
        BAIXO:    { bg: "#dcfce7", bgAtivo: "#16a34a", color: "#15803d", border: "#86efac" },
        ADEQUADO: { bg: "#dbeafe", bgAtivo: "#2563eb", color: "#1d4ed8", border: "#93c5fd" },
        MEDIO:    { bg: "#fef3c7", bgAtivo: "#ea580c", color: "#c2410c", border: "#fcd34d" },
        ALTO:     { bg: "#fee2e2", bgAtivo: "#dc2626", color: "#b91c1c", border: "#fca5a5" }
    };

    function _escaparHtmlMapa(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _escaparJsMapa(texto) {
        return String(texto ?? "")
            .replace(/\\/g, "\\\\")
            .replace(/'/g, "\\'")
            .replace(/"/g, "&quot;");
    }

    function _normalizarChaveCC(nome) {
        return String(nome || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .replace(/[º°]/g, "O")
            .toUpperCase()
            .replace(/[^A-Z0-9]+/g, " ")
            .replace(/\s+/g, " ")
            .trim();
    }

    async function carregarGruposKanbanMapa() {
        const selGrupo = document.getElementById("mapa-filtro-grupo-select");
        if (!selGrupo) return;

        try {
            const res = await fetch("/api/mapa-assistencial/agrupamentos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso || !Array.isArray(d.grupos)) return;

            GRUPOS_CC_MAPA = {};
            const opcoesHtml = ['<option value="TODOS">Setores: Todos</option>'];

            d.grupos.forEach(g => {
                const cod = String(g.codigo || "").trim();
                const nomeGrp = String(g.nome || g.label || cod).trim();
                if (!cod || !nomeGrp) return;
                const listaUnidades = g.unidades || [];
                GRUPOS_CC_MAPA[cod] = new Set(listaUnidades.map(_normalizarChaveCC));
                opcoesHtml.push(`<option value="${_escaparHtmlMapa(cod)}">Grupo: ${_escaparHtmlMapa(nomeGrp)} (${listaUnidades.length})</option>`);
            });

            selGrupo.innerHTML = opcoesHtml.join("");

            if (grupoAssistencialAtivo !== "TODOS" && GRUPOS_CC_MAPA[grupoAssistencialAtivo]) {
                selGrupo.value = grupoAssistencialAtivo;
            } else {
                grupoAssistencialAtivo = "TODOS";
                selGrupo.value = "TODOS";
            }
        } catch (_) {}
    }

    function aoMudarSelectGrupoKanban(valor) {
        grupoAssistencialAtivo = valor || "TODOS";

        if (grupoAssistencialAtivo !== "TODOS") {
            const setGrupo = GRUPOS_CC_MAPA[grupoAssistencialAtivo];
            if (setGrupo && complexoSelecionadoMapa !== "TODOS") {
                const temNoComplexoAtual = Array.from(setGrupo).some(nome =>
                    complexoSelecionadoMapa === "HB" ? nome.startsWith("HB ") : nome.startsWith("HCM ")
                );
                if (!temNoComplexoAtual) {
                    complexoSelecionadoMapa = "TODOS";
                    document.querySelectorAll(".mapa-comp-btn").forEach(b => {
                        b.classList.toggle("active", b.getAttribute("data-comp") === "TODOS");
                    });
                }
            }
        }

        renderizarVisualizacaoMapa();
    }

    function avaliarIndicadoresUnidade(u) {
        if (!u || !u.programado) {
            return {
                programado: false,
                acima75Ocup: false,
                indiceLeitos: { codigo: "PENDENTE", label: "Pendente", cor: "#64748b", badgeCls: "pend", valorFmt: "--", pctAltura: 0 },
                riscoPac: { codigo: "PENDENTE", label: "Pendente", cor: "#64748b", badgeCls: "pend", scoreFmt: "--", pctAltura: 0 },
                ocupacao: { codigo: "PENDENTE", label: "Pendente", cor: "#64748b", badgeCls: "pend", pctFmt: "--", pctAltura: 0 }
            };
        }

        const leitosCol = Number(u.leitos_por_colaborador || 0);
        const leitosColFmt = leitosCol.toLocaleString("pt-BR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
        const pctAlturaLeitos = Math.min(100, Math.max(14, Math.round((leitosCol / 10) * 100)));

        let indiceLeitos;
        if (leitosCol > 6.5) {
            indiceLeitos = { codigo: "ALTO", label: "Déficit", cor: "#ef4444", badgeCls: "crit", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        } else if (leitosCol > 6.0) {
            indiceLeitos = { codigo: "MEDIO", label: "Sem sobra", cor: "#ea580c", badgeCls: "warn", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        } else if (leitosCol >= 5.5) {
            indiceLeitos = { codigo: "ADEQUADO", label: "Adequado", cor: "#2563eb", badgeCls: "info", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        } else {
            indiceLeitos = { codigo: "BAIXO", label: "Sobra", cor: "#10b981", badgeCls: "ok", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        }

        const score = Number(u.pacientes_por_colaborador || 0);
        const scoreFmt = score.toLocaleString("pt-BR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
        const pctAlturaPac = Math.min(100, Math.max(14, Math.round((score / 10) * 100)));

        let riscoPac;
        if (score >= 8) {
            riscoPac = { codigo: "ALTO", label: "Risco alto", cor: "#ef4444", badgeCls: "crit", scoreFmt, pctAltura: pctAlturaPac };
        } else if (score > 6) {
            riscoPac = { codigo: "MEDIO", label: "Risco médio", cor: "#f59e0b", badgeCls: "warn", scoreFmt, pctAltura: pctAlturaPac };
        } else {
            riscoPac = { codigo: "BAIXO", label: "Risco baixo", cor: "#10b981", badgeCls: "ok", scoreFmt, pctAltura: pctAlturaPac };
        }

        const taxa = Number(u.taxa_ocupacao || 0);
        const pctFmt = `${Math.round(taxa)}%`;
        const pctAlturaOcup = Math.min(100, Math.max(14, Math.round(taxa)));
        const acima75Ocup = taxa > 75;

        let ocupacao;
        if (taxa >= 95) {
            ocupacao = { codigo: "ALTO", label: "Ocup. crítica", cor: "#ef4444", badgeCls: "crit", pctFmt, pctAltura: pctAlturaOcup };
        } else if (taxa > 75) {
            ocupacao = { codigo: "MEDIO", label: "Ocup. > 75%", cor: "#f59e0b", badgeCls: "warn", pctFmt, pctAltura: pctAlturaOcup };
        } else {
            ocupacao = { codigo: "BAIXO", label: "Ocup. normal", cor: "#10b981", badgeCls: "ok", pctFmt, pctAltura: pctAlturaOcup };
        }

        return {
            programado: true,
            acima75Ocup,
            indiceLeitos,
            riscoPac,
            ocupacao
        };
    }

    function atualizarVisualPillsMapa() {
        document.querySelectorAll(".mapa-indice-pill").forEach(btn => {
            const faixa = btn.getAttribute("data-faixa");
            const est = ESTILO_PILL_INDICE[faixa];
            if (!est) return;
            const ativo = (filtroPillAtivo === faixa);
            const esmaecido = (filtroPillAtivo !== "TODOS" && !ativo);

            btn.style.background = ativo ? est.bgAtivo : est.bg;
            btn.style.color = ativo ? "#ffffff" : est.color;
            btn.style.borderColor = ativo ? est.bgAtivo : est.border;
            btn.style.boxShadow = ativo ? "0 2px 8px rgba(15, 23, 42, 0.18)" : "none";
            btn.style.opacity = esmaecido ? "0.55" : "1";
        });

        document.querySelectorAll(".btn-limpar-filtro-indice-js").forEach(btnLimpar => {
            btnLimpar.style.display = (filtroPillAtivo !== "TODOS") ? "inline-flex" : "none";
        });
    }

    function toggleFiltroPillMapa(faixa) {
        filtroPillAtivo = (filtroPillAtivo === faixa) ? "TODOS" : faixa;
        atualizarVisualPillsMapa();
        renderizarVisualizacaoMapa();
    }

    function limparFiltroPillMapa() {
        filtroPillAtivo = "TODOS";
        atualizarVisualPillsMapa();
        renderizarVisualizacaoMapa();
    }

    function alternarModoVisualizacaoMapa(modo, btn) {
        if (_isModoIntegradaAtivo() || !temPermissaoUI("mapa_executivo")) {
            modoVisualizacaoMapa = "PREDIO";
            return;
        }
        modoVisualizacaoMapa = modo;
        document.querySelectorAll(".mapa-view-btn").forEach(b => b.classList.remove("active"));
        if (btn) btn.classList.add("active");
        renderizarVisualizacaoMapa();
    }

    function selecionarComplexoMapa(comp, btn) {
        complexoSelecionadoMapa = comp;
        document.querySelectorAll(".mapa-comp-btn").forEach(b => b.classList.remove("active"));
        if (btn) btn.classList.add("active");
        renderizarVisualizacaoMapa();
    }

    function aoMudarSelectIndicadorMapa(valor) {
        focoMetricaMapa = valor || "AMBOS";
        renderizarVisualizacaoMapa();
    }

    async function carregarMapaAssistencial() {
        const container = document.getElementById("mapa-predios-container");
        const btnAtualizar = document.getElementById("btn-mapa-atualizar");
        if (!container) return;

        _sincronizarInterfaceModoMapa();

        if (btnAtualizar) {
            btnAtualizar.disabled = true;
            btnAtualizar.classList.add("is-loading");
        }

        const inpData = document.getElementById("mapa-filtro-data");
        const selTurno = document.getElementById("mapa-filtro-turno");
        const params = new URLSearchParams();
        if (inpData && inpData.value) params.set("data", inpData.value);
        if (selTurno && selTurno.value) params.set("turno", selTurno.value);

        container.innerHTML = `<div class="matriz-dots-grid">${typeof window.gerarSkeletonCardsHtml === "function" ? window.gerarSkeletonCardsHtml(8) : '<div style="text-align:center; padding: 40px; color:#64748b;">Carregando dados assistenciais...</div>'}</div>`;

        const endpointMapa = _isModoIntegradaAtivo()
            ? "/api/gestor/mapa-integrado"
            : "/api/root/mapa-assistencial";

        try {
            const [res] = await Promise.all([
                fetch(`${endpointMapa}?${params.toString()}`, { cache: "no-store" }),
                carregarGruposKanbanMapa()
            ]);
            const d = await res.json();
            if (!d.sucesso) {
                container.innerHTML = `<div style="text-align:center; padding: 32px; color:#dc2626;">${_escaparHtmlMapa(d.mensagem)}</div>`;
                return;
            }

            mapaAssistencialData = d;
            if (inpData && !inpData.value && d.data_iso) {
                inpData.value = d.data_iso;
            }

            if (typeof atualizarCardsAssistenciaisVisaoGlobal === "function") {
                atualizarCardsAssistenciaisVisaoGlobal(d);
            }

            const r = d.resumo || {};
            document.getElementById("mapa-subtitulo-sync").innerText =
                `Data: ${d.data_br} • Turno: ${d.turno} • Programadas: ${r.unidades_programadas}/${r.total_unidades}` +
                (r.censo_atualizado_em ? ` • Último Censo MV: ${r.censo_atualizado_em}` : "");

            renderizarVisualizacaoMapa();
        } catch (err) {
            container.innerHTML = '<div style="text-align:center; padding: 32px; color:#dc2626;">Erro ao carregar mapa assistencial.</div>';
        } finally {
            if (btnAtualizar) {
                btnAtualizar.disabled = false;
                btnAtualizar.classList.remove("is-loading");
            }
        }
    }

    function renderizarVisualizacaoMapa() {
        if (!mapaAssistencialData) return;

        const complexosDoEscopo = (mapaAssistencialData.complexos || []).filter(c =>
            complexoSelecionadoMapa === "TODOS" || c.complexo === complexoSelecionadoMapa
        );

        if (!_isModoIntegradaAtivo() && modoVisualizacaoMapa === "MATRIZ") {
            renderizarMatrizCriticidade(complexosDoEscopo);
        } else {
            renderizarPredioMapa(complexosDoEscopo);
        }
    }

    function _formatarNomeUnidadeMatriz(nome) {
        return String(nome || "")
            .replace(/^HB\s*-\s*/i, "")
            .replace(/^HCM\s*-\s*/i, "")
            .trim();
    }

    function _unidadePassaFiltros(u, avaliacao, termo) {
        if (termo && !_normMapa(u.nome_unidade).includes(termo)) {
            return false;
        }

        if (grupoAssistencialAtivo !== "TODOS") {
            const setGrupo = GRUPOS_CC_MAPA[grupoAssistencialAtivo];
            const chaveNormalizada = _normalizarChaveCC(u.nome_unidade);
            if (!setGrupo || !setGrupo.has(chaveNormalizada)) {
                return false;
            }
        }

        if (filtroPillAtivo !== "TODOS") {
            if (!u.programado) return false;
            if (!_isModoIntegradaAtivo()) {
                return avaliacao.riscoPac.codigo === filtroPillAtivo;
            }
            return avaliacao.indiceLeitos.codigo === filtroPillAtivo;
        }

        return true;
    }

    function _mensagemVazioFiltroMapa() {
        if (grupoAssistencialAtivo !== "TODOS") {
            const sel = document.getElementById("mapa-filtro-grupo-select");
            const nomeGrp = sel?.options[sel.selectedIndex]?.text || grupoAssistencialAtivo;
            return `
                <div style="text-align:center; padding: 32px; color:#64748b; line-height:1.6;">
                    <strong>Nenhuma unidade visível para "${_escaparHtmlMapa(nomeGrp)}" com os filtros atuais.</strong><br>
                    <span style="font-size:0.8rem;">Verifique se os setores deste grupo estão ativados em <em>Configuração Global → Mapeamento Centro Custo</em> ou organizados no <em>Agrupamento Kanban</em>.</span>
                </div>
            `;
        }
        return '<div style="text-align:center; padding: 32px; color:#64748b;">Nenhuma unidade encontrada com o filtro aplicado.</div>';
    }

    function renderizarMatrizCriticidade(complexosFiltrados) {
        const container = document.getElementById("mapa-predios-container");
        const termo = _normMapa(document.getElementById("mapa-filtro-busca")?.value || "");

        unidadesMapaIndex.clear();
        const todasUnidades = [];

        complexosFiltrados.forEach(comp => {
            (comp.andares || []).forEach(andar => {
                (andar.blocos || []).forEach(bloco => {
                    (bloco.unidades || []).forEach(u => {
                        const avaliacao = avaliarIndicadoresUnidade(u);
                        const enriquecida = {
                            ...u,
                            avaliacao,
                            complexo_cod: comp.complexo,
                            andar_label: andar.andar_label
                        };
                        unidadesMapaIndex.set(u.nome_unidade, enriquecida);

                        if (_unidadePassaFiltros(u, avaliacao, termo)) {
                            todasUnidades.push(enriquecida);
                        }
                    });
                });
            });
        });

        if (!todasUnidades.length) {
            container.innerHTML = _mensagemVazioFiltroMapa();
            return;
        }

        todasUnidades.sort((a, b) => {
            if (focoMetricaMapa === "OCUPACAO") {
                const pA = PESO_ALERTA[a.avaliacao.ocupacao.codigo] || 9;
                const pB = PESO_ALERTA[b.avaliacao.ocupacao.codigo] || 9;
                if (pA !== pB) return pA - pB;
                return (b.taxa_ocupacao || 0) - (a.taxa_ocupacao || 0);
            }
            if (focoMetricaMapa === "CRITICIDADE_75") {
                const a75 = a.avaliacao.acima75Ocup ? 0 : 1;
                const b75 = b.avaliacao.acima75Ocup ? 0 : 1;
                if (a75 !== b75) return a75 - b75;
                if ((b.taxa_ocupacao || 0) !== (a.taxa_ocupacao || 0)) {
                    return (b.taxa_ocupacao || 0) - (a.taxa_ocupacao || 0);
                }
            }
            const pA = PESO_ALERTA[a.avaliacao.riscoPac.codigo] || 9;
            const pB = PESO_ALERTA[b.avaliacao.riscoPac.codigo] || 9;
            if (pA !== pB) return pA - pB;
            return (b.pacientes_por_colaborador || 0) - (a.pacientes_por_colaborador || 0);
        });

        const nodesHtml = todasUnidades.map(u => {
            const av = u.avaliacao;
            const rp = av.riscoPac;
            const oc = av.ocupacao;
            const nomeExibicao = _formatarNomeUnidadeMatriz(u.nome_unidade);
            const ca = u.conduta_assistencial;

            const condutaBadgeMatriz = ca
                ? `<span class="matriz-conduta-pill" title="Conduta Aplicada: ${_escaparHtmlMapa(ca.resumo_completo)}">✓ Conduta Aplicada</span>`
                : "";

            let indicadorTopo = rp;
            if (focoMetricaMapa === "OCUPACAO") {
                indicadorTopo = oc;
            } else if (focoMetricaMapa === "CRITICIDADE_75") {
                indicadorTopo = (u.programado && av.acima75Ocup)
                    ? { codigo: oc.codigo, label: `${oc.pctFmt} (>75%)`, cor: oc.cor }
                    : rp;
            }

            const bordaCardCls = `risco-borda-${indicadorTopo.codigo}`;
            const esmaecido75 = (focoMetricaMapa === "CRITICIDADE_75" && u.programado && !av.acima75Ocup) ? "is-below-75" : "";
            const unidadeAttr = _escaparJsMapa(u.nome_unidade);

            const tooltip = u.programado
                ? `${u.nome_unidade} (${u.andar_label}) • Ocupação: ${u.taxa_ocupacao}% • Pac/Colab: ${u.pacientes_por_colaborador}`
                : `${u.nome_unidade} (${u.andar_label}) • Sem programação no turno`;

            const colOcupHtml = `
                <div class="dot-col-box">
                    <span class="dot-col-val" style="color:${u.programado ? oc.cor : '#94a3b8'};">${oc.pctFmt}</span>
                    <div class="dot-col-track">
                        <div class="dot-col-fill" style="height:${oc.pctAltura}%; background:${oc.cor};"></div>
                    </div>
                    <span class="dot-col-lbl">OCUP.</span>
                </div>
            `;

            const colPacHtml = `
                <div class="dot-col-box">
                    <span class="dot-col-val" style="color:${u.programado ? rp.cor : '#94a3b8'};">${rp.scoreFmt}</span>
                    <div class="dot-col-track">
                        <div class="dot-col-fill" style="height:${rp.pctAltura}%; background:${rp.cor};"></div>
                    </div>
                    <span class="dot-col-lbl">PAC/COL</span>
                </div>
            `;

            let stageHtml = "";
            if (focoMetricaMapa === "CRITICIDADE") {
                stageHtml = `<div class="dot-cols-stage single-col">${colPacHtml}</div>`;
            } else if (focoMetricaMapa === "OCUPACAO" || focoMetricaMapa === "CRITICIDADE_75") {
                stageHtml = `<div class="dot-cols-stage single-col">${colOcupHtml}</div>`;
            } else {
                stageHtml = `<div class="dot-cols-stage">${colOcupHtml}${colPacHtml}</div>`;
            }

            return `
                <button
                    type="button"
                    class="matriz-dot-node ${bordaCardCls} ${esmaecido75}"
                    title="${_escaparHtmlMapa(tooltip)}"
                    onclick="abrirDetalheUnidadeMapa('${unidadeAttr}')"
                >
                    <div class="dot-node-top">
                        <span class="dot-circle-indicator" style="background:${indicadorTopo.cor};"></span>
                        <span class="dot-risk-tag" style="color:${indicadorTopo.cor};">${_escaparHtmlMapa(indicadorTopo.label)}</span>
                    </div>

                    ${stageHtml}

                    <span class="dot-node-label">${_escaparHtmlMapa(nomeExibicao)}</span>
                    ${condutaBadgeMatriz}
                </button>
            `;
        }).join("");

        const escopoLbl = complexoSelecionadoMapa === "TODOS"
            ? "HB + HCM + UNIDADES EXTERNAS"
            : complexoSelecionadoMapa;

        const mapSubModos = {
            AMBOS: "RADAR DUPLO: OCUPAÇÃO × CRITICIDADE (PAC/COLAB)",
            CRITICIDADE: "FOCO: CRITICIDADE ASSISTENCIAL (PAC/COLAB)",
            OCUPACAO: "FOCO: OCUPAÇÃO DE LEITOS (%)",
            CRITICIDADE_75: "DESTAQUE: UNIDADES COM OCUPAÇÃO ACIMA DE 75%"
        };

        container.innerHTML = `
            <div class="matriz-board-card">
                <div class="matriz-board-header">
                    <div>
                        <span class="matriz-board-kicker">${_escaparHtmlMapa(escopoLbl)} • ${mapSubModos[focoMetricaMapa] || mapSubModos.AMBOS}</span>
                        <h3 class="matriz-board-title">Matriz de Criticidade Assistencial (${todasUnidades.length} centros de custo)</h3>
                    </div>
                </div>

                <div class="matriz-dots-grid">
                    ${nodesHtml}
                </div>
            </div>
        `;
    }

    function renderizarPredioMapa(complexosFiltrados) {
        const container = document.getElementById("mapa-predios-container");
        if (!container || !mapaAssistencialData) return;

        const termo = _normMapa(document.getElementById("mapa-filtro-busca")?.value || "");
        const isIntegrada = _isModoIntegradaAtivo();
        unidadesMapaIndex.clear();

        if (!complexosFiltrados.length) {
            container.innerHTML = _mensagemVazioFiltroMapa();
            return;
        }

        const htmlComplexos = complexosFiltrados.map(comp => {
            const andaresHtml = (comp.andares || []).map(andar => {
                const blocosHtml = (andar.blocos || []).map(bloco => {
                    const unidadesFiltradas = (bloco.unidades || []).filter(u => {
                        const avaliacao = avaliarIndicadoresUnidade(u);
                        return _unidadePassaFiltros(u, avaliacao, termo);
                    });
                    if (!unidadesFiltradas.length) return "";

                    const cardsHtml = unidadesFiltradas.map(u => {
                        const avaliacao = avaliarIndicadoresUnidade(u);
                        const il = avaliacao.indiceLeitos;
                        const rp = avaliacao.riscoPac;
                        const oc = avaliacao.ocupacao;
                        unidadesMapaIndex.set(u.nome_unidade, { ...u, avaliacao });

                        const ca = u.conduta_assistencial;
                        const unidadeAttr = _escaparJsMapa(u.nome_unidade);
                        const condutaStrip = ca
                            ? `<div class="room-conduta-badge" title="${_escaparHtmlMapa(ca.resumo_completo)}">✓ Conduta Aplicada: <strong>${_escaparHtmlMapa(ca.conduta_label)}</strong></div>`
                            : "";

                        if (isIntegrada) {
                            const badgeGestor = u.programado
                                ? `${il.valorFmt} leitos/col • ${il.label}`
                                : "Pendente";
                            const leitosOpTxt = u.programado ? `${u.leitos_operacionais}` : "--";
                            const colabTxt = u.programado ? `${u.qtd_efetivos}` : "--";
                            const leitosColTxt = u.programado ? `${il.valorFmt}` : "--";

                            return `
                                <div class="unidade-room-card risco-${il.codigo}" tabindex="0" role="button" onclick="abrirDetalheUnidadeMapa('${unidadeAttr}')" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();abrirDetalheUnidadeMapa('${unidadeAttr}');}">
                                    <div class="room-top-line">
                                        <div class="room-name">${_escaparHtmlMapa(u.nome_unidade)}</div>
                                        <span class="room-badge ${il.badgeCls}">${_escaparHtmlMapa(badgeGestor)}</span>
                                    </div>
                                    ${condutaStrip}
                                    <div class="room-metrics-grid">
                                        <div class="room-metric-cell">
                                            <span>Leitos Op.</span>
                                            <strong>${leitosOpTxt}</strong>
                                        </div>
                                        <div class="room-metric-cell">
                                            <span>Equipe Efet.</span>
                                            <strong>${colabTxt}</strong>
                                        </div>
                                        <div class="room-metric-cell">
                                            <span>Leitos/Colab</span>
                                            <strong>${leitosColTxt}</strong>
                                        </div>
                                    </div>
                                    ${u.programado ? `<div class="room-progress-bar"><div class="room-progress-fill" style="width:${il.pctAltura}%; background:${il.cor};"></div></div>` : ""}
                                </div>
                            `;
                        }

                        const isModoOcup = (focoMetricaMapa === "OCUPACAO" || focoMetricaMapa === "CRITICIDADE_75");
                        const indicadorAtivo = isModoOcup ? oc : rp;
                        const barPct = u.programado
                            ? (focoMetricaMapa === "CRITICIDADE" ? rp.pctAltura : Math.min(100, Math.round(u.taxa_ocupacao)))
                            : 0;
                        const barColor = (focoMetricaMapa === "CRITICIDADE") ? rp.cor : oc.cor;

                        let badgeTxt = "Pendente";
                        if (u.programado) {
                            if (focoMetricaMapa === "CRITICIDADE") {
                                badgeTxt = `${rp.scoreFmt} pac/col • ${rp.label}`;
                            } else if (isModoOcup) {
                                badgeTxt = `${u.taxa_ocupacao}% • ${oc.label}`;
                            } else {
                                badgeTxt = `${u.taxa_ocupacao}% • ${rp.label}`;
                            }
                        }

                        const leitosTxt = u.programado ? `${u.pacientes_internados}/${u.leitos_operacionais}` : `${u.pacientes_internados}/--`;
                        const colabTxt = u.programado ? `${u.qtd_efetivos}` : "--";
                        const ratioTxt = u.programado ? `${u.pacientes_por_colaborador}` : "--";

                        return `
                            <div class="unidade-room-card risco-${indicadorAtivo.codigo}" tabindex="0" role="button" onclick="abrirDetalheUnidadeMapa('${unidadeAttr}')" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();abrirDetalheUnidadeMapa('${unidadeAttr}');}">
                                <div class="room-top-line">
                                    <div class="room-name">${_escaparHtmlMapa(u.nome_unidade)}</div>
                                    <span class="room-badge ${indicadorAtivo.badgeCls}">${_escaparHtmlMapa(badgeTxt)}</span>
                                </div>
                                ${condutaStrip}
                                <div class="room-metrics-grid">
                                    <div class="room-metric-cell">
                                        <span>Intern/Leit</span>
                                        <strong>${leitosTxt}</strong>
                                    </div>
                                    <div class="room-metric-cell">
                                        <span>Equipe Efet.</span>
                                        <strong>${colabTxt}</strong>
                                    </div>
                                    <div class="room-metric-cell">
                                        <span>Pac/Colab</span>
                                        <strong>${ratioTxt}</strong>
                                    </div>
                                </div>
                                ${u.programado ? `<div class="room-progress-bar"><div class="room-progress-fill" style="width:${barPct}%; background:${barColor};"></div></div>` : ""}
                            </div>
                        `;
                    }).join("");

                    return `
                        <div class="predio-bloco-box">
                            <div class="bloco-header-bar bl-${bloco.bloco_cod}">${_escaparHtmlMapa(bloco.bloco_label)}</div>
                            <div class="bloco-unidades-list">${cardsHtml}</div>
                        </div>
                    `;
                }).filter(Boolean).join("");

                if (!blocosHtml) return "";

                const andarExtraCls = andar.andar_cod === "TERREO"
                    ? "is-terreo"
                    : (andar.andar_cod === "SUBSOLO" ? "is-subsolo" : "");

                const totalSubAndar = isIntegrada
                    ? `${(andar.blocos || []).reduce((acc, b) => acc + (b.unidades || []).filter(u => _unidadePassaFiltros(u, avaliarIndicadoresUnidade(u), termo)).length, 0)} unid.`
                    : `${(andar.blocos || []).reduce((acc, b) => acc + (b.unidades || []).filter(u => _unidadePassaFiltros(u, avaliarIndicadoresUnidade(u), termo)).reduce((s, u) => s + (u.pacientes_internados || 0), 0), 0)} pac.`;

                return `
                    <div class="predio-andar-row">
                        <div class="andar-badge-col ${andarExtraCls}">
                            <div class="andar-badge-num">${_escaparHtmlMapa(andar.andar_label)}</div>
                            <div class="andar-badge-sub">${_escaparHtmlMapa(totalSubAndar)}</div>
                        </div>
                        <div class="andar-blocos-grid">${blocosHtml}</div>
                    </div>
                `;
            }).filter(Boolean).join("");

            if (!andaresHtml) return "";

            return `
                <div class="predio-wrapper">
                    <div class="predio-roof-banner">
                        <div class="predio-roof-cross">+</div>
                        <div>
                            <div class="predio-roof-title">${_escaparHtmlMapa(comp.complexo_label)}</div>
                            <div class="predio-roof-sub">Programação Assistencial • ${_escaparHtmlMapa(mapaAssistencialData.data_br)} (${_escaparHtmlMapa(mapaAssistencialData.turno)})</div>
                        </div>
                    </div>
                    <div class="predio-andares-stack">${andaresHtml}</div>
                </div>
            `;
        }).filter(Boolean).join("");

        container.innerHTML = htmlComplexos || _mensagemVazioFiltroMapa();
    }

    function abrirDetalheUnidadeMapa(nomeUnidade) {
        const u = unidadesMapaIndex.get(nomeUnidade);
        if (!u) return;

        unidadeModalAtual = u;
        const isIntegrada = _isModoIntegradaAtivo();
        const av = u.avaliacao || avaliarIndicadoresUnidade(u);
        const il = av.indiceLeitos;
        const rp = av.riscoPac;
        const ca = u.conduta_assistencial;
        const listaOcorr = Array.isArray(u.ocorrencias_dia) ? u.ocorrencias_dia : [];

        document.getElementById("mu-titulo").innerText = u.nome_unidade;
        document.getElementById("mu-subtitulo").innerText =
            `${u.bloco_label} • ${mapaAssistencialData.data_br} (${mapaAssistencialData.turno})`;

        const qtdAltas = Number(u.qtd_altas || 0);
        const qtdLeitosCedidos = Number(u.qtd_leitos_cedidos || 0);
        const qtdLeitosRegulados = Number(u.qtd_leitos_regulados || 0);

        const blocoCensoNirHtml = `
            <div style="margin-bottom:14px; background:#f8fafc; border:1px solid #dbe4f0; border-radius:12px; padding:11px 13px;">
                <div style="font-size:0.72rem; font-weight:800; color:#475569; text-transform:uppercase; letter-spacing:0.04em; margin-bottom:8px;">
                    Movimentação Censo MV • Alta Médica &amp; Regulação NIR
                </div>
                <div style="display:grid; grid-template-columns: repeat(3, 1fr); gap:8px;">
                    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:10px; padding:8px 10px;">
                        <div style="font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">Qtd. Altas (Médica)</div>
                        <div style="font-size:1.1rem; font-weight:800; color:#059669; margin-top:2px; font-variant-numeric:tabular-nums;">${qtdAltas}</div>
                    </div>
                    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:10px; padding:8px 10px;">
                        <div style="font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">Leitos Cedidos (NIR)</div>
                        <div style="font-size:1.1rem; font-weight:800; color:#1d4ed8; margin-top:2px; font-variant-numeric:tabular-nums;">${qtdLeitosCedidos}</div>
                    </div>
                    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:10px; padding:8px 10px;">
                        <div style="font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">Leitos Regulados (NIR)</div>
                        <div style="font-size:1.1rem; font-weight:800; color:#d97706; margin-top:2px; font-variant-numeric:tabular-nums;">${qtdLeitosRegulados}</div>
                    </div>
                </div>
            </div>
        `;

        const remsHtml = (u.remanejamentos && u.remanejamentos.length)
            ? u.remanejamentos.map(r => `
                <div style="display:flex; justify-content:space-between; align-items:center; padding:7px 10px; border-radius:8px; background:#f8fafc; border:1px solid #e2e8f0; font-size:0.8rem;">
                    <span><strong>${r.tipo === "EMPRESTIMO" ? "Emprestou para" : "Recebeu de"}:</strong> ${_escaparHtmlMapa(r.unidade_contraparte)}</span>
                    <span class="status-pill ${r.tipo === "EMPRESTIMO" ? "pill-pendente" : "pill-analisada"}">${r.quantidade} colab.</span>
                </div>
            `).join("")
            : '<div style="font-size:0.8rem; color:#64748b;">Sem remanejamentos registrados neste turno.</div>';

        const listaRegistrosHtml = listaOcorr.length
            ? `<div style="margin-top:12px; display:flex; flex-direction:column; gap:8px;">
                   <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; color:#1e40af;">
                       Ocorrências Registradas no Dia (${listaOcorr.length})
                   </div>
                   ${listaOcorr.map(item => {
                       const isAssist = (item.categoria_ocorrencia || "ADMINISTRATIVA").toUpperCase() === "ASSISTENCIAL";
                       const corBg = isAssist ? "#f0fdf4" : "#eff6ff";
                       const corBorda = isAssist ? "#86efac" : "#93c5fd";
                       const corTitulo = isAssist ? "#065f46" : "#1d4ed8";
                       return `
                           <div style="padding:11px 14px; border-radius:12px; background:${corBg}; border:1.5px solid ${corBorda}; font-size:0.82rem; color:#0f172a; line-height:1.45;">
                               <div style="font-size:0.7rem; font-weight:800; text-transform:uppercase; color:${corTitulo}; margin-bottom:3px;">
                                   ${_escaparHtmlMapa(isAssist ? "Ocorrência Assistencial" : "Conduta Aplicada • Administrativa")}
                               </div>
                               <div>${_escaparHtmlMapa(item.resumo_completo || "")}</div>
                               <div style="font-size:0.72rem; color:#475569; margin-top:4px;">Por ${_escaparHtmlMapa(item.registrado_por || "")} em ${_escaparHtmlMapa(item.atualizado_em || "")}</div>
                           </div>
                       `;
                   }).join("")}
               </div>`
            : (ca
                ? `<div style="margin-top:12px; background:#eff6ff; border:1.5px solid #93c5fd; border-radius:12px; padding:12px 14px; font-size:0.83rem; color:#1e3a8a; line-height:1.5;">
                       <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1d4ed8; margin-bottom:4px;">
                           ✓ Conduta Aplicada
                       </div>
                       <div><strong>Ocorrência:</strong> ${_escaparHtmlMapa((ca.ocorrencias_lista || []).join(" + "))}</div>
                       <div><strong>Conduta:</strong> ${_escaparHtmlMapa(ca.resumo_completo)}</div>
                       <div style="font-size:0.74rem; color:#475569; margin-top:4px;">Registrado por ${_escaparHtmlMapa(ca.registrado_por)} em ${_escaparHtmlMapa(ca.atualizado_em)}</div>
                   </div>`
                : "");

        const body = document.getElementById("mu-conteudo");
        if (!u.programado) {
            body.innerHTML = `
                <div style="background:#fffbeb; border:1px solid #fde68a; border-radius:12px; padding:16px; color:#92400e; font-size:0.86rem; line-height:1.5; margin-bottom:12px;">
                    <strong>Programação Assistencial ainda não lançada para este turno.</strong>
                    ${isIntegrada ? "<br>Você pode registrar empréstimo ou recebimento de colaborador acima; o saldo será pré-carregado no relatório da unidade." : `<br>Pacientes internados no Censo MV atual: <strong>${u.internados_censo_atual}</strong>.`}
                </div>
                ${blocoCensoNirHtml}
                <div style="margin-bottom:12px;">
                    <div style="font-size:0.78rem; font-weight:800; color:#334155; margin-bottom:6px; text-transform:uppercase;">Remanejamentos no Turno</div>
                    <div style="display:flex; flex-direction:column; gap:6px;">${remsHtml}</div>
                </div>
                ${listaRegistrosHtml}
            `;
        } else {
            const badgeTopoModal = isIntegrada
                ? `<span class="room-badge ${il.badgeCls}" style="font-size:0.74rem; padding:4px 10px;">${_escaparHtmlMapa(il.label.toUpperCase())} (${il.valorFmt} leitos/colab)</span>`
                : `<span class="room-badge ${rp.badgeCls}" style="font-size:0.74rem; padding:4px 10px;">${_escaparHtmlMapa(rp.label.toUpperCase())} (${u.pacientes_por_colaborador} pac/colab)</span>`;

            const gridMetricasModal = isIntegrada
                ? `
                    <div class="detalhe-grid" style="margin-bottom:14px;">
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Físicos / Bloq.</div><div class="detalhe-item-val">${u.leitos_fisicos} / ${u.leitos_bloqueados}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Operac. / Vagos</div><div class="detalhe-item-val">${u.leitos_operacionais} / ${u.leitos_vagos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Equipe Prog. → Efetiva</div><div class="detalhe-item-val">${u.qtd_programados} → ${u.qtd_efetivos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Índice Leitos / Colab</div><div class="detalhe-item-val">${il.valorFmt} (${_escaparHtmlMapa(il.label)})</div></div>
                    </div>
                `
                : `
                    <div class="detalhe-grid" style="margin-bottom:14px;">
                        <div class="detalhe-item"><div class="detalhe-item-label">Pacientes Internados</div><div class="detalhe-item-val">${u.pacientes_internados}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Taxa de Ocupação</div><div class="detalhe-item-val">${u.taxa_ocupacao}%</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Físicos / Bloq.</div><div class="detalhe-item-val">${u.leitos_fisicos} / ${u.leitos_bloqueados}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Operac. / Vagos</div><div class="detalhe-item-val">${u.leitos_operacionais} / ${u.leitos_vagos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Equipe Prog. → Efetiva</div><div class="detalhe-item-val">${u.qtd_programados} → ${u.qtd_efetivos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Pac/Colab • Leitos/Colab</div><div class="detalhe-item-val">${u.pacientes_por_colaborador} • ${il.valorFmt} (${_escaparHtmlMapa(il.label)})</div></div>
                    </div>
                `;

            body.innerHTML = `
                <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:12px;">
                    <span style="font-size:0.8rem; color:#475569;">Lançado por <strong>${_escaparHtmlMapa(u.gestor_nome)}</strong> em ${_escaparHtmlMapa(u.atualizado_em)}</span>
                    ${badgeTopoModal}
                </div>

                ${gridMetricasModal}

                ${blocoCensoNirHtml}

                <div style="margin-bottom:12px;">
                    <div style="font-size:0.78rem; font-weight:800; color:#334155; margin-bottom:6px; text-transform:uppercase;">Remanejamentos no Turno</div>
                    <div style="display:flex; flex-direction:column; gap:6px;">${remsHtml}</div>
                </div>

                ${u.observacao ? `<div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:10px; padding:10px 12px; font-size:0.82rem; color:#334155;"><strong>Observação do Gestor:</strong> ${_escaparHtmlMapa(u.observacao)}</div>` : ""}

                ${listaRegistrosHtml}
            `;
        }

        document.getElementById("modal-detalhe-unidade-mapa").style.display = "flex";
    }

    function fecharModalUnidadeMapa() {
        document.getElementById("modal-detalhe-unidade-mapa").style.display = "none";
    }

    function abrirModalRemanejamentoIntegrada() {
        if (!temPermissaoUI("mapa_integrada") || !unidadeModalAtual || !mapaAssistencialData) return;

        const form = document.getElementById("form-remanejamento-integrada");
        if (form) form.reset();

        document.getElementById("rem-int-subtitulo").innerText =
            `${unidadeModalAtual.nome_unidade} • ${mapaAssistencialData.data_br} (${mapaAssistencialData.turno})`;

        const selUnidades = document.getElementById("rem-int-contraparte");
        const todas = (mapaAssistencialData.todas_unidades_nomes || Array.from(unidadesMapaIndex.keys()))
            .filter(nome => nome !== unidadeModalAtual.nome_unidade)
            .sort((a, b) => a.localeCompare(b));

        selUnidades.innerHTML = '<option value="">Selecione a unidade...</option>' +
            todas.map(n => `<option value="${_escaparHtmlMapa(n)}">${_escaparHtmlMapa(n)}</option>`).join("");

        aoMudarTipoRemanejamentoIntegrada();
        document.getElementById("modal-remanejamento-integrada").style.display = "flex";
    }

    function fecharModalRemanejamentoIntegrada() {
        const modal = document.getElementById("modal-remanejamento-integrada");
        if (modal) modal.style.display = "none";
    }

    function aoMudarTipoRemanejamentoIntegrada() {
        const tipo = document.querySelector('input[name="rem_int_tipo"]:checked')?.value || "EMPRESTIMO";
        const isEmp = tipo === "EMPRESTIMO";

        const lblContra = document.getElementById("lbl-rem-int-contraparte");
        if (lblContra) {
            lblContra.innerText = isEmp
                ? "Unidade de Destino (quem recebe) *"
                : "Unidade de Origem (quem empresta) *";
        }

        const selJust = document.getElementById("rem-int-justificativa-sel");
        if (selJust) {
            const lista = isEmp ? JUSTIFICATIVAS_INT_EMP : JUSTIFICATIVAS_INT_REC;
            selJust.innerHTML = lista.map(j => `<option value="${_escaparHtmlMapa(j)}">${_escaparHtmlMapa(j)}</option>`).join("");
        }
        aoMudarJustificativaRemIntegrada();
    }

    function aoMudarJustificativaRemIntegrada() {
        const val = document.getElementById("rem-int-justificativa-sel")?.value || "";
        const wrapOutro = document.getElementById("rem-int-outro-wrap");
        if (wrapOutro) {
            wrapOutro.style.display = (val === "Outro") ? "block" : "none";
        }
    }

    async function salvarRemanejamentoIntegrada(e) {
        e.preventDefault();
        if (!temPermissaoUI("mapa_integrada") || !unidadeModalAtual || !mapaAssistencialData) return;

        const tipo = document.querySelector('input[name="rem_int_tipo"]:checked')?.value || "EMPRESTIMO";
        const qtd = parseInt(document.getElementById("rem-int-qtd")?.value || "0", 10);
        const contraparte = (document.getElementById("rem-int-contraparte")?.value || "").trim();
        const justSel = (document.getElementById("rem-int-justificativa-sel")?.value || "").trim();
        const justOutro = (document.getElementById("rem-int-justificativa-outro")?.value || "").trim();

        if (!contraparte) {
            mostrarToast("Selecione a unidade contraparte.", true);
            return;
        }
        if (qtd < 1 || qtd > 15) {
            mostrarToast("Informe uma quantidade entre 1 e 15 colaboradores.", true);
            return;
        }

        let justificativaFinal = justSel;
        if (justSel === "Outro") {
            if (justOutro.length < 5) {
                mostrarToast("Descreva o motivo com pelo menos 5 caracteres.", true);
                return;
            }
            justificativaFinal = `Outro: ${justOutro}`;
        }

        const btn = document.getElementById("btn-salvar-rem-integrada");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/gestor/mapa-integrado/remanejamento", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    nome_unidade: unidadeModalAtual.nome_unidade,
                    data_programacao: mapaAssistencialData.data_iso,
                    turno: mapaAssistencialData.turno,
                    tipo,
                    quantidade: qtd,
                    unidade_contraparte: contraparte,
                    justificativa: justificativaFinal,
                }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                const nomeUnidadeSalva = unidadeModalAtual.nome_unidade;
                fecharModalRemanejamentoIntegrada();
                await carregarMapaAssistencial();
                abrirDetalheUnidadeMapa(nomeUnidadeSalva);
            }
        } catch (err) {
            mostrarToast("Erro ao registrar movimentação.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Confirmar Movimentação";
        }
    }

    function aoMudarCategoriaOcorrenciaMapa() {
        const cat = document.querySelector('input[name="ro_categoria_tipo"]:checked')?.value || "";
        const blAssist = document.getElementById("ro-bloco-assistencial");
        const blAdm = document.getElementById("ro-bloco-administrativa");
        if (blAssist) blAssist.style.display = (cat === "ASSISTENCIAL") ? "block" : "none";
        if (blAdm) blAdm.style.display = (cat === "ADMINISTRATIVA") ? "flex" : "none";
    }

    async function abrirModalRegistroOcorrenciaMapa() {
        if (!temPermissaoUI("mapa_registrar_ocorrencia") || !unidadeModalAtual || !mapaAssistencialData) return;

        document.getElementById("form-registro-ocorrencia-mapa").reset();
        document.getElementById("ro-subtitulo").innerText =
            `${unidadeModalAtual.nome_unidade} • ${mapaAssistencialData.data_br} (${mapaAssistencialData.turno})`;

        if (!mapaAssistencialData.condutas_catalogo || !mapaAssistencialData.condutas_catalogo.length) {
            try {
                const res = await fetch("/api/root/configuracao-global/condutas", { cache: "no-store" });
                const d = await res.json();
                if (d.sucesso && d.condutas) {
                    mapaAssistencialData.condutas_catalogo = d.condutas;
                }
            } catch (_) {}
        }

        renderizarOpcoesCondutasRO("", [], "");
        aoMudarCategoriaOcorrenciaMapa();
        document.getElementById("modal-registro-ocorrencia-mapa").style.display = "flex";
    }

    function fecharModalRegistroOcorrenciaMapa() {
        const modal = document.getElementById("modal-registro-ocorrencia-mapa");
        if (modal) modal.style.display = "none";
    }

    function renderizarOpcoesCondutasRO(condutaSelecionada = "", setoresPreSelecionados = [], textoOutrosPrevio = "") {
        const container = document.getElementById("ro-lista-condutas-dinamica");
        if (!container) return;

        const catalogo = mapaAssistencialData?.condutas_catalogo || [];
        if (!catalogo.length) {
            container.innerHTML = '<div style="font-size:0.82rem; color:#64748b;">Nenhuma conduta cadastrada na Configuração Global.</div>';
            return;
        }

        container.innerHTML = catalogo.map(item => {
            const checked = condutaSelecionada === item.codigo ? "checked" : "";
            let extraHtml = "";

            if (item.tipo_complemento === "SETORES_ORIGEM") {
                extraHtml = `
                    <div id="ro-box-setores-origem" style="display:none; margin:4px 0 4px 22px; padding:12px; border-radius:11px; background:#eff6ff; border:1.5px solid #93c5fd;">
                        <label style="display:block; font-size:0.78rem; font-weight:800; color:#1e3a8a; margin-bottom:6px;">
                            Selecione o(s) setor(es) de origem *
                        </label>
                        <input
                            type="text"
                            id="ro-filtro-setor-origem"
                            class="input-control"
                            style="padding:6px 10px; font-size:0.79rem; margin-bottom:8px;"
                            placeholder="Filtrar setor de origem..."
                            oninput="filtrarListaSetoresOrigemRO()"
                        >
                        <div id="ro-lista-setores-origem" style="max-height:150px; overflow-y:auto; display:flex; flex-direction:column; gap:5px; background:#ffffff; border:1px solid #cbd5e1; border-radius:9px; padding:8px;"></div>
                    </div>
                `;
            } else if (item.tipo_complemento === "TEXTO_LIVRE") {
                extraHtml = `
                    <div id="ro-box-outros" style="display:none; margin:4px 0 0 22px;">
                        <textarea
                            id="ro-txt-outros"
                            class="textarea-control"
                            style="min-height:74px;"
                            placeholder="Descreva a conduta aplicada..."
                        >${_escaparHtmlMapa(textoOutrosPrevio)}</textarea>
                    </div>
                `;
            }

            return `
                <label class="ro-radio-row">
                    <input type="radio" name="ro_conduta" value="${_escaparHtmlMapa(item.codigo)}" data-complemento="${_escaparHtmlMapa(item.tipo_complemento)}" ${checked} onchange="aoMudarCondutaMapa()">
                    <span>${_escaparHtmlMapa(item.nome)}</span>
                </label>
                ${extraHtml}
            `;
        }).join("");

        popularListaSetoresOrigemRO(setoresPreSelecionados);
        aoMudarCondutaMapa();
    }

    function popularListaSetoresOrigemRO(selecionados = []) {
        const container = document.getElementById("ro-lista-setores-origem");
        if (!container) return;

        const nomesTodos = (mapaAssistencialData?.todas_unidades_nomes || Array.from(unidadesMapaIndex.keys()))
            .filter(nome => nome !== unidadeModalAtual?.nome_unidade)
            .sort((a, b) => a.localeCompare(b));

        const setSel = new Set(selecionados);
        container.innerHTML = nomesTodos.map(nome => `
            <label class="ro-setor-item" data-texto="${_escaparHtmlMapa(_normMapa(nome))}" style="display:flex; align-items:center; gap:8px; padding:5px 7px; border-radius:7px; font-size:0.79rem; font-weight:600; color:#1e293b; cursor:pointer;">
                <input type="checkbox" name="ro_setores_origem" value="${_escaparHtmlMapa(nome)}" ${setSel.has(nome) ? "checked" : ""}>
                <span>${_escaparHtmlMapa(nome)}</span>
            </label>
        `).join("");
    }

    function filtrarListaSetoresOrigemRO() {
        const termo = _normMapa(document.getElementById("ro-filtro-setor-origem")?.value || "");
        document.querySelectorAll("#ro-lista-setores-origem .ro-setor-item").forEach(el => {
            el.style.display = el.dataset.texto.includes(termo) ? "flex" : "none";
        });
    }

    function aoMudarCondutaMapa() {
        const radioMarcado = document.querySelector('input[name="ro_conduta"]:checked');
        const tipoComp = radioMarcado?.getAttribute("data-complemento") || "NENHUM";

        const boxSetores = document.getElementById("ro-box-setores-origem");
        const boxOutros = document.getElementById("ro-box-outros");
        if (boxSetores) boxSetores.style.display = (tipoComp === "SETORES_ORIGEM") ? "block" : "none";
        if (boxOutros) boxOutros.style.display = (tipoComp === "TEXTO_LIVRE") ? "block" : "none";
    }

    async function salvarRegistroOcorrenciaMapa(e) {
        e.preventDefault();
        if (!temPermissaoUI("mapa_registrar_ocorrencia") || !unidadeModalAtual || !mapaAssistencialData) return;

        const categoria = document.querySelector('input[name="ro_categoria_tipo"]:checked')?.value || "";
        if (!categoria) {
            mostrarToast("Selecione Ocorrência Assistencial ou Ocorrência Administrativa.", true);
            return;
        }

        let payload = {
            nome_unidade: unidadeModalAtual.nome_unidade,
            data_programacao: mapaAssistencialData.data_iso,
            turno: mapaAssistencialData.turno,
            categoria_ocorrencia: categoria,
        };

        if (categoria === "ASSISTENCIAL") {
            const relato = (document.getElementById("ro-relato-assistencial")?.value || "").trim();
            if (relato.length < 3) {
                mostrarToast("Descreva a ocorrência assistencial antes de salvar.", true);
                return;
            }
            payload.relato_assistencial = relato;
        } else {
            const ocorrAusencia = document.getElementById("ro-chk-ausencia").checked;
            const ocorrCancelamento = document.getElementById("ro-chk-cancelamento").checked;
            const radioMarcado = document.querySelector('input[name="ro_conduta"]:checked');
            const condutaTipo = radioMarcado?.value || "";
            const tipoComp = radioMarcado?.getAttribute("data-complemento") || "NENHUM";

            if (!ocorrAusencia && !ocorrCancelamento) {
                mostrarToast("Marque pelo menos uma ocorrência (Ausência ou Cancelamento de empréstimo).", true);
                return;
            }
            if (!condutaTipo) {
                mostrarToast("Selecione uma conduta antes de salvar.", true);
                return;
            }

            const setoresOrigem = Array.from(document.querySelectorAll('input[name="ro_setores_origem"]:checked'))
                .map(cb => cb.value);
            const outrosTexto = (document.getElementById("ro-txt-outros")?.value || "").trim();

            if (tipoComp === "SETORES_ORIGEM" && !setoresOrigem.length) {
                mostrarToast("Selecione pelo menos um setor de origem.", true);
                return;
            }
            if (tipoComp === "TEXTO_LIVRE" && outrosTexto.length < 3) {
                mostrarToast("Descreva a conduta aplicada no campo aberto.", true);
                return;
            }

            payload = {
                ...payload,
                ocorrencia_ausencia: ocorrAusencia,
                ocorrencia_cancelamento_emprestimo: ocorrCancelamento,
                conduta_tipo: condutaTipo,
                setores_origem: setoresOrigem,
                outros_texto: outrosTexto,
            };
        }

        const btn = document.getElementById("btn-salvar-ro-mapa");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/root/mapa-assistencial/ocorrencia-conduta", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                const nomeUnidadeSalva = unidadeModalAtual.nome_unidade;
                fecharModalRegistroOcorrenciaMapa();
                await carregarMapaAssistencial();
                abrirDetalheUnidadeMapa(nomeUnidadeSalva);
            }
        } catch (err) {
            mostrarToast("Erro ao salvar registro de ocorrência.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Salvar Ocorrência";
        }
    }
</script>
```

### Arquivo: `app/views/html/primeiro_acesso.html`
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Primeiro Acesso | FUNFARME</title>
    <style>
        :root {
            --funfarme-blue: #1e3a8a;
            --funfarme-blue-dark: #172554;
            --funfarme-blue-hover: #1d4ed8;
            --accent: #0284c7;
            --success: #059669;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border-color: #cbd5e1;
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
            background: linear-gradient(145deg, #1e3a8a 0%, #172554 100%);
            background-image:
                radial-gradient(circle at 20% 15%, rgba(56, 189, 248, 0.16), transparent 45%),
                radial-gradient(circle at 85% 85%, rgba(2, 132, 199, 0.18), transparent 45%),
                linear-gradient(145deg, #1e3a8a 0%, #172554 100%);
            color: var(--text-main);
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            min-height: 100dvh;
            padding: 20px;
        }

        .wrapper {
            width: 100%;
            max-width: 410px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .logo-top {
            height: 112px;
            width: auto;
            object-fit: contain;
            margin-bottom: 20px;
            filter: drop-shadow(0 4px 12px rgba(0, 0, 0, 0.25));
            transition: transform 0.2s ease;
        }

        .logo-top:hover {
            transform: scale(1.02);
        }

        @media (max-width: 480px) {
            .logo-top {
                height: 86px;
                margin-bottom: 16px;
            }

            .card {
                padding: 26px 20px;
            }
        }

        .card {
            width: 100%;
            background: rgba(255, 255, 255, 0.97);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.35);
            border-radius: 20px;
            padding: 32px 28px;
            box-shadow: 0 22px 45px rgba(2, 6, 23, 0.38);
        }

        .card-header {
            text-align: center;
            margin-bottom: 22px;
        }

        .icon-badge {
            width: 48px;
            height: 48px;
            border-radius: 14px;
            background: linear-gradient(135deg, #1e3a8a, #0284c7);
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 12px auto;
            box-shadow: 0 6px 16px rgba(30, 58, 138, 0.25);
        }

        .card-header h1 {
            font-size: 1.25rem;
            font-weight: 800;
            color: var(--funfarme-blue);
            letter-spacing: -0.3px;
        }

        .card-header p {
            font-size: 0.82rem;
            color: var(--text-muted);
            margin-top: 4px;
        }

        .form-group {
            margin-bottom: 14px;
        }

        .form-group label {
            display: block;
            font-size: 0.78rem;
            font-weight: 700;
            color: #334155;
            margin-bottom: 5px;
        }

        .input-wrap {
            position: relative;
            display: flex;
            align-items: center;
        }

        .form-group input {
            width: 100%;
            min-height: 44px;
            padding: 11px 14px;
            border-radius: 11px;
            border: 1px solid var(--border-color);
            background: #ffffff;
            color: var(--text-main);
            font-size: 0.9rem;
            outline: none;
            transition: border-color 0.18s ease, box-shadow 0.18s ease;
        }

        .input-wrap input {
            padding-right: 44px;
        }

        .form-group input:hover {
            border-color: #94a3b8;
        }

        .form-group input:focus {
            border-color: var(--funfarme-blue-hover);
            box-shadow: 0 0 0 3px rgba(30, 58, 138, 0.14);
        }

        .input-codigo {
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            font-size: 1rem !important;
            font-weight: 800;
            letter-spacing: 2.5px;
            text-transform: uppercase;
            color: var(--funfarme-blue) !important;
            background: #f8fafc !important;
        }

        .toggle-pass {
            position: absolute;
            right: 8px;
            width: 34px;
            height: 34px;
            background: none;
            border: none;
            border-radius: 8px;
            color: var(--text-muted);
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: background-color 0.15s ease, color 0.15s ease;
        }

        .toggle-pass:hover {
            background: #f1f5f9;
            color: var(--funfarme-blue);
        }

        .toggle-pass:focus-visible,
        .btn-submit:focus-visible,
        .footer-link a:focus-visible {
            outline: 3px solid rgba(2, 132, 199, 0.45);
            outline-offset: 2px;
        }

        .validation-checklist {
            display: flex;
            flex-direction: column;
            gap: 5px;
            padding: 10px 12px;
            border-radius: 11px;
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            margin-bottom: 14px;
            font-size: 0.76rem;
            font-weight: 600;
            color: var(--text-muted);
        }

        .check-rule {
            display: flex;
            align-items: center;
            gap: 7px;
            transition: color 0.15s ease;
        }

        .check-rule.is-ok {
            color: var(--success);
            font-weight: 700;
        }

        .btn-submit {
            width: 100%;
            min-height: 46px;
            padding: 12px 16px;
            margin-top: 4px;
            border: none;
            border-radius: 11px;
            background: linear-gradient(135deg, #1e3a8a, #1d4ed8);
            color: #ffffff;
            font-size: 0.92rem;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 6px 18px rgba(30, 58, 138, 0.28);
            transition: transform 0.15s ease, box-shadow 0.2s ease, opacity 0.2s ease;
        }

        .btn-submit:hover:not(:disabled) {
            transform: translateY(-1px);
            box-shadow: 0 8px 22px rgba(30, 58, 138, 0.35);
        }

        .btn-submit:active:not(:disabled) {
            transform: translateY(0);
        }

        .btn-submit:disabled {
            opacity: 0.65;
            cursor: not-allowed;
            transform: none;
        }

        .alert {
            margin-top: 14px;
            padding: 10px 12px;
            border-radius: 10px;
            font-size: 0.81rem;
            font-weight: 600;
            text-align: center;
            display: none;
            line-height: 1.4;
        }

        .alert-danger {
            background: #fef2f2;
            color: #dc2626;
            border: 1px solid #fecaca;
        }

        .alert-success {
            background: #ecfdf5;
            color: #059669;
            border: 1px solid #a7f3d0;
        }

        .footer-link {
            text-align: center;
            margin-top: 18px;
            padding-top: 14px;
            border-top: 1px solid #e2e8f0;
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .footer-link a {
            color: var(--funfarme-blue);
            font-weight: 700;
            text-decoration: none;
            border-radius: 4px;
        }

        .footer-link a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="wrapper">
        <img
            src="{{ url_for('static', filename='img/Logo_funfarme.png') }}"
            onerror="this.onerror=null; this.src='../img/Logo_funfarme.png';"
            alt="FUNFARME"
            class="logo-top"
        >

        <div class="card">
            <div class="card-header">
                <div class="icon-badge" aria-hidden="true">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"></path>
                    </svg>
                </div>
                <h1>Primeiro Acesso</h1>
                <p>Valide seu convite e crie sua senha</p>
            </div>

            <form id="form-primeiro-acesso">
                <div class="form-group">
                    <label for="codigo_convite">Código do Convite</label>
                    <input type="text" id="codigo_convite" class="input-codigo" required maxlength="16" placeholder="A1B2C3D4" autocomplete="off">
                </div>

                <div class="form-group">
                    <label for="cpf">CPF</label>
                    <input type="text" id="cpf" inputmode="numeric" required maxlength="14" placeholder="000.000.000-00">
                </div>

                <div class="form-group">
                    <label for="senha">Nova Senha</label>
                    <div class="input-wrap">
                        <input type="password" id="senha" required minlength="6" placeholder="Mínimo 6 caracteres" autocomplete="new-password">
                        <button type="button" class="toggle-pass" onclick="alternarVisibilidade('senha')" title="Mostrar/Ocultar" aria-label="Mostrar ou ocultar nova senha">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                                <circle cx="12" cy="12" r="3"></circle>
                            </svg>
                        </button>
                    </div>
                </div>

                <div class="form-group">
                    <label for="confirmar_senha">Confirmar Senha</label>
                    <div class="input-wrap">
                        <input type="password" id="confirmar_senha" required minlength="6" placeholder="Repita a senha" autocomplete="new-password">
                        <button type="button" class="toggle-pass" onclick="alternarVisibilidade('confirmar_senha')" title="Mostrar/Ocultar" aria-label="Mostrar ou ocultar confirmação de senha">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                                <circle cx="12" cy="12" r="3"></circle>
                            </svg>
                        </button>
                    </div>
                </div>

                <div class="validation-checklist" aria-live="polite">
                    <div id="rule-cpf" class="check-rule">• CPF completo (11 dígitos)</div>
                    <div id="rule-len" class="check-rule">• Senha com no mínimo 6 caracteres</div>
                    <div id="rule-match" class="check-rule">• Senhas conferem</div>
                </div>

                <button type="submit" class="btn-submit" id="btn-ativar">Ativar Acesso</button>
            </form>

            <div id="alert-box" class="alert" role="alert" aria-live="polite"></div>

            <div class="footer-link">
                Já tem acesso? <a href="/login">Entrar</a>
            </div>
        </div>
    </div>

    <script>
        const params = new URLSearchParams(window.location.search);
        const codigoUrl = params.get("codigo");
        if (codigoUrl) {
            document.getElementById("codigo_convite").value = codigoUrl.replace(/\s+/g, "").trim().toUpperCase();
        }

        function alternarVisibilidade(idCampo) {
            const input = document.getElementById(idCampo);
            input.type = input.type === "password" ? "text" : "password";
        }

        function ocultarAlertaPA() {
            const box = document.getElementById("alert-box");
            if (box && box.style.display === "block") {
                box.style.display = "none";
            }
        }

        function atualizarChecklistPrimeiroAcesso() {
            ocultarAlertaPA();
            const cpfDigits = (document.getElementById("cpf").value || "").replace(/\D/g, "");
            const senha = document.getElementById("senha").value || "";
            const conf = document.getElementById("confirmar_senha").value || "";

            const okCpf = cpfDigits.length === 11;
            const okLen = senha.length >= 6;
            const okMatch = senha.length > 0 && senha === conf;

            const elCpf = document.getElementById("rule-cpf");
            const elLen = document.getElementById("rule-len");
            const elMatch = document.getElementById("rule-match");

            if (elCpf) {
                elCpf.classList.toggle("is-ok", okCpf);
                elCpf.innerText = (okCpf ? "✓ " : "• ") + "CPF completo (11 dígitos)";
            }
            if (elLen) {
                elLen.classList.toggle("is-ok", okLen);
                elLen.innerText = (okLen ? "✓ " : "• ") + "Senha com no mínimo 6 caracteres";
            }
            if (elMatch) {
                elMatch.classList.toggle("is-ok", okMatch);
                elMatch.innerText = (okMatch ? "✓ " : "• ") + "Senhas conferem";
            }
        }

        document.getElementById("codigo_convite").addEventListener("input", (e) => {
            ocultarAlertaPA();
            e.target.value = e.target.value.replace(/\s+/g, "").toUpperCase();
        });

        document.getElementById("cpf").addEventListener("input", (e) => {
            let v = e.target.value.replace(/\D/g, "").slice(0, 11);
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d{1,2})$/, "$1-$2");
            e.target.value = v;
            atualizarChecklistPrimeiroAcesso();
        });

        document.getElementById("senha").addEventListener("input", atualizarChecklistPrimeiroAcesso);
        document.getElementById("confirmar_senha").addEventListener("input", atualizarChecklistPrimeiroAcesso);

        function exibirAlerta(msg, sucesso = false) {
            const box = document.getElementById("alert-box");
            box.className = sucesso ? "alert alert-success" : "alert alert-danger";
            box.innerText = msg;
            box.style.display = "block";
        }

        document.getElementById("form-primeiro-acesso").addEventListener("submit", async (e) => {
            e.preventDefault();
            const btn = document.getElementById("btn-ativar");
            if (btn.disabled) return;

            const codigo_convite = document.getElementById("codigo_convite").value.replace(/\s+/g, "").trim().toUpperCase();
            const cpf = document.getElementById("cpf").value.replace(/\D/g, "");
            const senha = document.getElementById("senha").value;
            const confirmar_senha = document.getElementById("confirmar_senha").value;

            document.getElementById("alert-box").style.display = "none";

            if (cpf.length !== 11) {
                exibirAlerta("CPF inválido.");
                return;
            }
            if (senha.length < 6) {
                exibirAlerta("Senha mínima de 6 caracteres.");
                return;
            }
            if (senha !== confirmar_senha) {
                exibirAlerta("As senhas não conferem.");
                return;
            }

            btn.disabled = true;
            btn.innerText = "Ativando...";

            try {
                const res = await fetch("/api/primeiro-acesso", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ codigo_convite, cpf, senha })
                });

                const data = await res.json();

                if (res.ok && data.sucesso) {
                    exibirAlerta("Acesso ativado! Redirecionando...", true);
                    setTimeout(() => { window.location.href = "/login"; }, 1400);
                } else {
                    exibirAlerta(data.mensagem || "Código ou CPF inválido.");
                    btn.disabled = false;
                    btn.innerText = "Ativar Acesso";
                }
            } catch (err) {
                exibirAlerta("Erro ao conectar com o servidor.");
                btn.disabled = false;
                btn.innerText = "Ativar Acesso";
            }
        });
    </script>
</body>
</html>
```

### Arquivo: `app/views/html/programacao_assistencial.html`
```html
<section id="aba-programacao" class="tab-content">
    <div class="prog-wrapper">

        {% if tem_perm('prog_gerar_relatorio') %}
        <div id="view-prog-gerar" class="prog-card-main">
            <div class="prog-header">
                <div class="prog-header-left">
                    <div class="prog-header-icon">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="3"></rect>
                            <path d="M12 8v8"></path>
                            <path d="M8 12h8"></path>
                        </svg>
                    </div>
                    <div>
                        <h2 class="prog-title">Programação Assistencial</h2>
                        <p class="prog-subtitle">Dimensionamento, leitos e cobertura por turno</p>
                    </div>
                </div>

                <div class="prog-header-actions">
                    <span id="prog-censo-sync-badge" class="prog-sync-pill" title="Atualizado via planilha MV a cada 30 min">
                        <span class="prog-sync-dot"></span>
                        <span id="lbl-prog-censo-sync">Censo: carregando...</span>
                    </span>

                    {% if tem_perm('prog_consultar_relatorios') %}
                    <button type="button" class="btn btn-outline" onclick="alternarVisaoProgramacao('CONSULTAR')">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <circle cx="11" cy="11" r="8"></circle>
                            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                        </svg>
                        <span>Consultar Relatórios</span>
                        <span id="badge-btn-consultar-inline" class="nav-badge-count" style="display:none; margin-left:4px;">0</span>
                    </button>
                    {% endif %}
                </div>
            </div>

            <div class="prog-progress-wrap">
                <div class="prog-progress-top">
                    <span class="prog-progress-label" id="lbl-prog-step-titulo">Etapa 1 de 4 • Unidade e Turno</span>
                    <span class="prog-progress-badge" id="lbl-prog-step-pct">25% concluído</span>
                </div>
                <div class="prog-progress-track">
                    <div class="prog-progress-fill" id="barra-prog-step-fill" style="width: 25%;"></div>
                </div>
            </div>

            <div id="prog-banner-edicao" class="prog-edit-banner" style="display:none;">
                <span id="lbl-prog-banner-edicao">Relatório existente carregado. Salvar irá atualizar este turno.</span>
            </div>

            <div id="prog-step-1" class="prog-step-pane active">
                <div class="prog-section">
                    <div class="prog-section-title">Unidade, data e turno</div>

                    <div class="prog-grid-step1">
                        <div class="prog-field prog-field-unidade">
                            <label for="prog-select-unidade">Unidade *</label>
                            <input
                                type="text"
                                id="prog-filtro-unidade"
                                class="prog-input-pill"
                                style="margin-bottom: 6px; font-size: 0.82rem; padding: 7px 14px;"
                                placeholder="Filtrar unidade..."
                                oninput="filtrarSelectUnidadesProg()"
                            >
                            <select id="prog-select-unidade" class="prog-input-pill" onchange="limparErroCampo(this); carregarContextoProgramacao()"></select>
                        </div>

                        <div class="prog-field">
                            <label for="prog-data">Data *</label>
                            <input type="date" id="prog-data" class="prog-input-pill" onchange="limparErroCampo(this); carregarContextoProgramacao()">
                        </div>

                        <div class="prog-field">
                            <label>Turno *</label>
                            <div id="prog-turno-group" class="prog-turno-switch" role="group" aria-label="Selecionar Turno">
                                <button type="button" id="btn-turno-pendente" class="prog-turno-btn active" onclick="selecionarTurnoProgramacao('')">
                                    Selecione
                                </button>
                                <button type="button" id="btn-turno-diurno" class="prog-turno-btn" onclick="selecionarTurnoProgramacao('DIURNO')">
                                    Diurno
                                </button>
                                <button type="button" id="btn-turno-noturno" class="prog-turno-btn" onclick="selecionarTurnoProgramacao('NOTURNO')">
                                    Noturno
                                </button>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="prog-footer-actions">
                    <button type="button" class="btn btn-primary" onclick="avancarStepProgramacao(1)">
                        Próximo →
                    </button>
                </div>
            </div>

            <div id="prog-step-2" class="prog-step-pane" style="display:none;">
                <div class="prog-section" style="display:flex; flex-direction:column; gap:18px;">
                    <div class="prog-section-title" style="margin-bottom:0;">Equipe e leitos</div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:16px 18px;">
                        <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:14px;">
                            <div style="display:flex; align-items:center; gap:8px; font-size:0.88rem; font-weight:800; color:#0f172a;">
                                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                    <circle cx="9" cy="7" r="4"></circle>
                                    <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                                    <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                                </svg>
                                <span>Composição da equipe</span>
                            </div>
                            <span style="font-size:0.76rem; font-weight:800; color:#059669; background:#ecfdf5; border:1px solid #a7f3d0; padding:4px 11px; border-radius:999px; font-variant-numeric:tabular-nums;">
                                Total Aux/Téc: <strong id="lbl-total-aux-step2">0</strong>
                            </span>
                        </div>

                        <div class="prog-grid-2-step2" style="margin-bottom:12px;">
                            <div class="prog-field">
                                <label for="prog-busca-enfermeiro">Enfermeiro(a) — Crachá ou nome *</label>
                                <div class="prog-autocomplete-wrap">
                                    <input
                                        type="text"
                                        id="prog-busca-enfermeiro"
                                        class="prog-input-pill"
                                        placeholder="Digite crachá ou nome..."
                                        autocomplete="off"
                                        oninput="limparErroCampo(this); buscarEnfermeiroProgDebounced()"
                                    >
                                    <div id="prog-resultados-enfermeiro" class="prog-autocomplete-results"></div>
                                </div>
                                <div id="prog-lista-enfermeiros" class="prog-chips-list"></div>
                            </div>

                            <div class="prog-field">
                                <label for="prog-aux-12h">Aux/Téc. Enfermagem — Plantão 12h *</label>
                                <input
                                    type="number"
                                    id="prog-aux-12h"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    placeholder="Ex: 5"
                                    oninput="limparErroCampo(this); atualizarTotalAuxiliaresStep2()"
                                >
                            </div>
                        </div>

                        <div id="box-aux-6h-diurno" class="prog-grid-2-step2">
                            <div class="prog-field">
                                <label for="prog-aux-6h-manha">Aux/Téc. Enfermagem — 6h Manhã</label>
                                <input
                                    type="number"
                                    id="prog-aux-6h-manha"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    value="0"
                                    placeholder="0"
                                    oninput="limparErroCampo(this); atualizarTotalAuxiliaresStep2()"
                                >
                            </div>

                            <div class="prog-field">
                                <label for="prog-aux-6h-tarde">Aux/Téc. Enfermagem — 6h Tarde</label>
                                <input
                                    type="number"
                                    id="prog-aux-6h-tarde"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    value="0"
                                    placeholder="0"
                                    oninput="limparErroCampo(this); atualizarTotalAuxiliaresStep2()"
                                >
                            </div>
                        </div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:16px 18px;">
                        <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:12px;">
                            <span style="font-size:0.88rem; font-weight:800; color:#0f172a;">Leitos e ocupação da unidade</span>
                            <span id="lbl-censo-step2-info" style="font-size:0.75rem; font-weight:700; color:#1e40af; background:#eff6ff; border:1px solid #bfdbfe; padding:3px 10px; border-radius:999px; font-variant-numeric:tabular-nums;">
                                Censo MV: 0 internados
                            </span>
                        </div>

                        <div class="prog-grid-2-step2">
                            <div class="prog-field">
                                <label for="prog-leitos-fisicos">Leitos disponíveis *</label>
                                <input
                                    type="number"
                                    id="prog-leitos-fisicos"
                                    class="prog-input-pill"
                                    min="1"
                                    step="1"
                                    placeholder="Ex: 40"
                                    oninput="limparErroCampo(this); recalcularIndicadoresProgramacao()"
                                >
                            </div>

                            <div class="prog-field">
                                <label for="prog-leitos-bloqueados">Leitos bloqueados</label>
                                <input
                                    type="number"
                                    id="prog-leitos-bloqueados"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    value="0"
                                    placeholder="0"
                                    oninput="limparErroCampo(this); recalcularIndicadoresProgramacao()"
                                >
                            </div>
                        </div>

                        <div id="box-pacientes-manual-step2" style="display:none; margin-top:12px; padding-top:12px; border-top:1px dashed #cbd5e1;">
                            <div class="prog-grid-2-step2" style="align-items:center;">
                                <div class="prog-field">
                                    <label for="prog-pacientes-internados-manual">Pacientes internados no turno (Censo sem dados) *</label>
                                    <input
                                        type="number"
                                        id="prog-pacientes-internados-manual"
                                        class="prog-input-pill"
                                        min="0"
                                        step="1"
                                        value="0"
                                        placeholder="Ex: 28"
                                        oninput="limparErroCampo(this); recalcularIndicadoresProgramacao()"
                                    >
                                </div>
                                <div style="font-size:0.76rem; color:#475569; line-height:1.4;">
                                    Esta unidade não possui internados ativos no Censo MV automático no momento. Informe a quantidade atual de pacientes para calcular a taxa de ocupação.
                                </div>
                            </div>
                        </div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:16px 18px;">
                        <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                            <div>
                                <div style="display:flex; align-items:center; gap:8px; font-size:0.88rem; font-weight:800; color:#0f172a;">
                                    <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                        <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                        <circle cx="8.5" cy="7" r="4"></circle>
                                        <line x1="20" y1="8" x2="20" y2="14"></line>
                                        <line x1="23" y1="11" x2="17" y2="11"></line>
                                    </svg>
                                    <span>Equipe tem colaboradores novos? *</span>
                                </div>
                                <span style="font-size:0.75rem; color:#64748b; display:block; margin-top:2px;">
                                    Profissionais em integração que assumem quantidade reduzida de pacientes
                                </span>
                            </div>

                            <div style="display:inline-flex; gap:8px;">
                                <label class="prog-rem-choice-card choice-neutral" style="margin:0;">
                                    <input type="radio" name="prog_tem_novos" value="0" checked onchange="aoMudarTemColabNovos()">
                                    <div class="prog-rem-choice-body" style="padding: 7px 16px; border-radius:999px;">
                                        <strong>Não</strong>
                                    </div>
                                </label>
                                <label class="prog-rem-choice-card choice-in" style="margin:0;">
                                    <input type="radio" name="prog_tem_novos" value="1" onchange="aoMudarTemColabNovos()">
                                    <div class="prog-rem-choice-body" style="padding: 7px 16px; border-radius:999px;">
                                        <strong>Sim</strong>
                                    </div>
                                </label>
                            </div>
                        </div>

                        <div id="box-colaboradores-novos" style="display:none; margin-top:14px; padding-top:14px; border-top:1px dashed #cbd5e1;">
                            <div class="prog-grid-2-step2" style="align-items:center; margin-bottom:12px;">
                                <div class="prog-field">
                                    <label for="prog-qtd-colab-novos">Quantos colaboradores novos estão no turno? *</label>
                                    <input
                                        type="number"
                                        id="prog-qtd-colab-novos"
                                        class="prog-input-pill"
                                        min="1"
                                        max="20"
                                        step="1"
                                        value="1"
                                        oninput="limparErroCampo(this); renderizarCamposColabNovos()"
                                    >
                                </div>

                                <div style="background:#ecfdf5; border:1px solid #a7f3d0; border-radius:12px; padding:10px 14px; display:flex; align-items:center; justify-content:space-between;">
                                    <span style="font-size:0.78rem; font-weight:700; color:#065f46;">Total de pacientes com os novos</span>
                                    <strong id="lbl-total-pac-novos" style="font-size:1.05rem; font-weight:800; color:#059669; font-variant-numeric:tabular-nums;">0 pacientes</strong>
                                </div>
                            </div>

                            <div id="grid-inputs-colab-novos" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(220px, 1fr)); gap:10px;"></div>
                        </div>
                    </div>
                </div>

                <div class="prog-footer-actions prog-footer-between">
                    <button type="button" class="btn btn-secondary" onclick="irParaStepProgramacao(1)">
                        ← Voltar
                    </button>
                    <button type="button" class="btn btn-primary" onclick="avancarStepProgramacao(2)">
                        Próximo →
                    </button>
                </div>
            </div>

            <div id="prog-step-3" class="prog-step-pane" style="display:none;">
                <div class="prog-section">
                    <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:14px;">
                        <div class="prog-section-title" id="lbl-step3-subtitulo" style="margin-bottom:0;">
                            Etapa 3.1 • Necessidade de Readequação da Equipe
                        </div>
                        <span id="badge-step3-subetapa" style="font-size:0.74rem; font-weight:800; color:#1e40af; background:#eff6ff; border:1px solid #bfdbfe; padding:4px 12px; border-radius:999px;">
                            Passo 1 de 2 • Readequação
                        </span>
                    </div>

                    <div id="prog-substep-3-1">
                        <div id="banner-mov-integrada-previa" style="display:none; margin-bottom:14px; padding:12px 15px; border-radius:12px; background:#eff6ff; border:1.5px solid #93c5fd; color:#1e3a8a; font-size:0.82rem; line-height:1.45;">
                            <strong>⇄ Movimentação Integrada / Remanejamento pré-vinculado para este turno:</strong>
                            <div id="lista-mov-integrada-previa" style="margin-top:6px; display:flex; flex-direction:column; gap:5px;"></div>
                        </div>

                        <div id="prog-substep-3-1-pergunta">
                            <div class="prog-grid-2-step2" style="margin-bottom: 14px;">
                                <label class="prog-rem-choice-card choice-neutral">
                                    <input type="radio" name="prog_houve_remanejamento" value="NAO" checked onchange="aoMudarHouveRemanejamento()">
                                    <div class="prog-rem-choice-body">
                                        <span class="prog-rem-choice-icon icon-neutral">
                                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                                <polyline points="20 6 9 17 4 12"></polyline>
                                            </svg>
                                        </span>
                                        <div>
                                            <strong>Sem Nova Readequação</strong>
                                            <span>Avançar para Solicitação de Hora Extra</span>
                                        </div>
                                    </div>
                                </label>

                                <label class="prog-rem-choice-card choice-in">
                                    <input type="radio" name="prog_houve_remanejamento" value="SIM" onchange="aoMudarHouveRemanejamento()">
                                    <div class="prog-rem-choice-body">
                                        <span class="prog-rem-choice-icon icon-in">
                                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                                <polyline points="17 1 21 5 17 9"></polyline>
                                                <path d="M3 11V9a4 4 0 0 1 4-4h14"></path>
                                                <polyline points="7 23 3 19 7 15"></polyline>
                                                <path d="M21 13v2a4 4 0 0 1-4 4H3"></path>
                                            </svg>
                                        </span>
                                        <div>
                                            <strong>Houve readequação</strong>
                                            <span>Emprestar ou receber colaboradores (debita/credita nos dois setores)</span>
                                        </div>
                                    </div>
                                </label>
                            </div>
                        </div>

                        <div id="box-config-remanejamento" style="display:none; background:#f8fafc; border:1px solid #cbd5e1; border-radius:16px; padding:16px 18px;">
                            <div id="box-selecao-tipo-mov">
                                <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:10px;">
                                    Qual foi o tipo de readequação? *
                                </div>

                                <div id="grid-tipo-mov-rem" class="prog-grid-2-step2">
                                    <label id="card-escolha-emprestar" class="prog-rem-choice-card choice-out">
                                        <input type="radio" name="prog_tipo_rem_mov" value="EMPRESTIMO" onchange="aoMudarTipoMovRemanejamento()">
                                        <div class="prog-rem-choice-body" style="padding:11px 14px;">
                                            <span class="prog-rem-choice-icon icon-out">
                                                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                                    <line x1="7" y1="17" x2="17" y2="7"></line>
                                                    <polyline points="7 7 17 7 17 17"></polyline>
                                                </svg>
                                            </span>
                                            <div>
                                                <strong>Emprestar</strong>
                                                <span>Subtrai de mim e credita no setor de destino</span>
                                            </div>
                                        </div>
                                    </label>

                                    <label id="card-escolha-receber" class="prog-rem-choice-card choice-in">
                                        <input type="radio" name="prog_tipo_rem_mov" value="RECEBIMENTO" onchange="aoMudarTipoMovRemanejamento()">
                                        <div class="prog-rem-choice-body" style="padding:11px 14px;">
                                            <span class="prog-rem-choice-icon icon-in">
                                                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                                    <line x1="17" y1="7" x2="7" y2="17"></line>
                                                    <polyline points="17 17 7 17 7 7"></polyline>
                                                </svg>
                                            </span>
                                            <div>
                                                <strong>Receber</strong>
                                                <span>Adiciona para mim e subtrai do setor de origem</span>
                                            </div>
                                        </div>
                                    </label>
                                </div>
                            </div>

                            <div id="box-qtd-cards-remanejamento" style="display:none;">
                                <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; padding-bottom:12px; margin-bottom:12px; border-bottom:1px dashed #cbd5e1;">
                                    <span id="badge-tipo-rem-ativo" class="status-pill pill-pendente" style="font-size:0.76rem;">
                                        Empréstimo de Colaboradores
                                    </span>
                                    <button
                                        type="button"
                                        class="btn btn-outline btn-sm"
                                        onclick="voltarEscolhaTipoRemanejamento()"
                                    >
                                        ← Alterar tipo (Emprestar / Receber)
                                    </button>
                                </div>

                                <div class="prog-grid-2-step2" style="align-items:center; margin-bottom: 12px;">
                                    <div class="prog-field">
                                        <label id="lbl-qtd-colab-rem" for="prog-qtd-colab-rem">Quantidade de colaboradores *</label>
                                        <input
                                            type="number"
                                            id="prog-qtd-colab-rem"
                                            class="prog-input-pill"
                                            min="1"
                                            max="15"
                                            step="1"
                                            value="1"
                                            oninput="limparErroCampo(this); renderizarCardsColaboradoresRem()"
                                        >
                                    </div>

                                    <div style="background:#eff6ff; border:1px solid #bfdbfe; border-radius:12px; padding:10px 14px; font-size:0.79rem; font-weight:700; color:#1e40af;">
                                        Preencha cada card e clique no botão para confirmar.
                                    </div>
                                </div>

                                <div id="container-cards-colaboradores-rem" style="display:flex; flex-direction:column; gap:10px;"></div>
                            </div>

                            <div id="prog-lista-remanejamentos-wrap" style="margin-top: 14px; display:none;">
                                <div class="prog-lista-header">Movimentações vinculadas ao turno</div>
                                <div id="prog-lista-remanejamentos" class="prog-rem-items"></div>
                            </div>
                        </div>

                        <div class="prog-footer-actions prog-footer-between" style="margin-top: 18px;">
                            <button type="button" class="btn btn-secondary" onclick="irParaStepProgramacao(2)">
                                ← Voltar
                            </button>
                            <button type="button" class="btn btn-primary" onclick="avancarSubstep3ParaHoraExtra()">
                                Próximo: Solicitar Hora Extra →
                            </button>
                        </div>
                    </div>

                    <div id="prog-substep-3-2" style="display:none;">
                        <div class="prog-grid-2-step2" style="margin-bottom: 14px;">
                            <label class="prog-rem-choice-card choice-neutral">
                                <input type="radio" name="prog_houve_he" value="NAO" checked onchange="aoMudarHouveHoraExtra()">
                                <div class="prog-rem-choice-body">
                                    <span class="prog-rem-choice-icon icon-neutral">
                                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                            <polyline points="20 6 9 17 4 12"></polyline>
                                        </svg>
                                    </span>
                                    <div>
                                        <strong>Não solicitar hora extra</strong>
                                        <span>Avançar direto para o Resumo</span>
                                    </div>
                                </div>
                            </label>

                            <label class="prog-rem-choice-card choice-he">
                                <input type="radio" name="prog_houve_he" value="SIM" onchange="aoMudarHouveHoraExtra()">
                                <div class="prog-rem-choice-body">
                                    <span class="prog-rem-choice-icon icon-he">
                                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                            <circle cx="12" cy="12" r="10"></circle>
                                            <polyline points="12 6 12 12 16 14"></polyline>
                                        </svg>
                                    </span>
                                    <div>
                                        <strong>Solicitar Hora Extra</strong>
                                        <span>Enviar pedido de cobertura para aprovação</span>
                                    </div>
                                </div>
                            </label>
                        </div>

                        <div id="prog-box-hora-extra" class="prog-remanejamento-box mode-he" style="display:none;">
                            <div class="prog-rem-box-header">
                                <span class="prog-mode-badge badge-he">
                                    SOLICITAÇÃO DE HORA EXTRA
                                </span>
                                <span class="prog-rem-hint">Informe a quantidade, o gestor aprovador e as justificativas</span>
                            </div>

                            <div class="prog-grid-2-step2" style="margin-bottom: 12px;">
                                <div class="prog-field">
                                    <label for="prog-he-select-autorizador">Para qual gestor solicitar a Hora Extra? *</label>
                                    <select id="prog-he-select-autorizador" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this)">
                                        <option value="">Selecione o gestor aprovador...</option>
                                    </select>
                                </div>

                                <div class="prog-field">
                                    <label for="prog-qtd-horas-extras">Quantidade de Horas Extras (funcionários) *</label>
                                    <input
                                        type="number"
                                        id="prog-qtd-horas-extras"
                                        class="prog-input-pill prog-control-h"
                                        min="1"
                                        max="15"
                                        step="1"
                                        value="1"
                                        placeholder="Ex: 3"
                                        oninput="limparErroCampo(this); renderizarCardsHorasExtras()"
                                    >
                                </div>
                            </div>

                            <div id="container-cards-horas-extras" style="display:flex; flex-direction:column; gap:10px;"></div>
                        </div>

                        <div class="prog-footer-actions prog-footer-between" style="margin-top: 18px;">
                            <button type="button" class="btn btn-secondary" onclick="voltarParaSubstep3Remanejamento()">
                                ← Voltar para Readequação
                            </button>
                            <button type="button" class="btn btn-primary" onclick="avancarStepProgramacao(3)">
                                Ver Resumo →
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <div id="prog-step-4" class="prog-step-pane" style="display:none;">
                <div class="prog-section" style="display:flex; flex-direction:column; gap:18px;">
                    <div class="prog-section-title" style="margin-bottom:0;">Resumo consolidado do turno</div>

                    <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#047857; margin-bottom:10px;">
                            1. Identificação do Turno
                        </div>
                        <div class="prog-resumo-contexto" style="background:transparent; border:none; padding:0;">
                            <div>
                                <span class="prog-resumo-lbl">Unidade Assistencial</span>
                                <strong id="resumo-unidade-nome">--</strong>
                            </div>
                            <div>
                                <span class="prog-resumo-lbl">Data e Turno</span>
                                <strong id="resumo-data-turno">--</strong>
                            </div>
                            <div>
                                <span class="prog-resumo-lbl">Enfermeiro(a) Responsável</span>
                                <strong id="resumo-enfermeiros-nomes">--</strong>
                            </div>
                        </div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#334155; margin-bottom:12px;">
                            2. Dimensionamento da Equipe
                        </div>

                        <div style="background:#ffffff; border:1.5px solid #cbd5e1; border-radius:14px; padding:14px 16px; margin-bottom:12px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:12px;">
                            <div>
                                <span style="display:block; font-size:0.76rem; font-weight:700; color:#64748b;">Total de Aux/Téc. Programados na Escala</span>
                                <div style="display:flex; align-items:baseline; gap:8px; margin-top:2px;">
                                    <strong id="stat-prog-base" style="font-size:1.75rem; font-weight:800; color:#0f172a; font-variant-numeric:tabular-nums;">0</strong>
                                    <span style="font-size:0.82rem; font-weight:600; color:#475569;">colaboradores escalados</span>
                                </div>
                            </div>

                            <div style="display:flex; flex-wrap:wrap; gap:8px;">
                                <div style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:10px; padding:7px 12px; text-align:center; min-width:102px;">
                                    <span style="display:block; font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">Plantão 12h</span>
                                    <strong id="stat-prog-12h-val" style="font-size:0.95rem; font-weight:800; color:#0f172a; font-variant-numeric:tabular-nums;">0 colab.</strong>
                                </div>
                                <div id="card-resumo-6hm" style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:10px; padding:7px 12px; text-align:center; min-width:102px;">
                                    <span style="display:block; font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">6h Manhã</span>
                                    <strong id="stat-prog-6hm-val" style="font-size:0.95rem; font-weight:800; color:#0f172a; font-variant-numeric:tabular-nums;">0 colab.</strong>
                                </div>
                                <div id="card-resumo-6ht" style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:10px; padding:7px 12px; text-align:center; min-width:102px;">
                                    <span style="display:block; font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">6h Tarde</span>
                                    <strong id="stat-prog-6ht-val" style="font-size:0.95rem; font-weight:800; color:#0f172a; font-variant-numeric:tabular-nums;">0 colab.</strong>
                                </div>
                            </div>
                        </div>

                        <div class="prog-equipe-cards" style="margin-top:0;">
                            <div class="prog-mini-stat" style="background:#ffffff;">
                                <span class="prog-mini-lbl">Empréstimo</span>
                                <strong class="prog-mini-val val-red" id="stat-prog-emp">-0</strong>
                            </div>
                            <div class="prog-mini-stat" style="background:#ffffff;">
                                <span class="prog-mini-lbl">Recebidos</span>
                                <strong class="prog-mini-val val-green" id="stat-prog-rec">+0</strong>
                            </div>
                            <div class="prog-mini-stat stat-highlight">
                                <span class="prog-mini-lbl">Quadro Colaboradores</span>
                                <strong class="prog-mini-val val-blue" id="stat-prog-efetivos">0</strong>
                            </div>
                            <div class="prog-mini-stat" style="background:#eff6ff; border-color:#bfdbfe;">
                                <span class="prog-mini-lbl" style="color:#1e40af;">Solicitação HE</span>
                                <strong class="prog-mini-val" style="color:#1d4ed8;" id="stat-prog-he">0</strong>
                            </div>
                        </div>

                        <div id="resumo-box-novos" style="display:none; margin-top: 12px; padding: 12px 14px; border-radius: 12px; background: #ffffff; border: 1px solid #a7f3d0;">
                            <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; color:#047857; margin-bottom:8px;" id="resumo-novos-titulo">
                                Colaboradores Novos
                            </div>
                            <div id="resumo-novos-cards" style="display:flex; flex-wrap:wrap; gap:8px;"></div>
                        </div>
                    </div>

                    <div id="resumo-box-cobertura-extra" style="display:none; background:#eff6ff; border:1px solid #bfdbfe; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#1e40af; margin-bottom:8px;">
                            3. Movimentações e Solicitações de Hora Extra
                        </div>
                        <div id="resumo-cobertura-extra-texto" style="font-size:0.84rem; color:#1e3a8a; line-height:1.55;">--</div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#334155; margin-bottom:12px;">
                            4. Ocupação de Leitos e Indicadores Assistenciais
                        </div>

                        <div class="prog-kpi-grid">
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Leitos disponíveis</span>
                                <strong class="prog-kpi-val" id="ind-leitos-fisicos">0</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Internados</span>
                                <strong class="prog-kpi-val" id="ind-pacientes-internados">0</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Leitos vagos</span>
                                <strong class="prog-kpi-val" id="ind-leitos-vagos">0</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Taxa de ocupação</span>
                                <strong class="prog-kpi-val" id="ind-taxa-ocupacao">0,00%</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Pacientes / colab.</span>
                                <strong class="prog-kpi-val" id="ind-pac-por-colab">0,00</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Leitos / colab.</span>
                                <strong class="prog-kpi-val" id="ind-leitos-por-colab">0,00</strong>
                            </div>
                        </div>

                        <div class="prog-ocupacao-bar-wrap">
                            <div class="prog-ocupacao-top">
                                <span>Ocupação hospitalar</span>
                                <span id="lbl-ocupacao-detalhe">0 pacientes em 0 leitos operacionais</span>
                            </div>
                            <div class="prog-ocupacao-track">
                                <div id="barra-ocupacao-fill" class="prog-ocupacao-fill" style="width: 0%;"></div>
                            </div>
                        </div>
                    </div>

                    <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#334155; margin-bottom:8px;">
                            5. Observações Gerais do Turno
                        </div>
                        <textarea
                            id="prog-observacao"
                            class="textarea-control"
                            style="min-height: 72px;"
                            placeholder="Digite aqui observações adicionais do turno (opcional)..."
                            oninput="atualizarPreviewObservacaoResumo()"
                        ></textarea>
                        <div id="preview-obs-resumo-box" style="margin-top:8px; padding:8px 12px; border-radius:10px; background:#f8fafc; border:1px dashed #cbd5e1; font-size:0.8rem; color:#475569;">
                            <strong>Pré-visualização no relatório:</strong> <span id="lbl-preview-obs-resumo">Nenhuma observação adicional digitada.</span>
                        </div>
                    </div>
                </div>

                <div class="prog-footer-actions prog-footer-between">
                    <button type="button" class="btn btn-secondary" onclick="irParaStepProgramacao(3)">
                        ← Voltar
                    </button>
                    <button type="button" id="btn-salvar-programacao" class="btn btn-primary" onclick="salvarProgramacaoAssistencial()">
                        Salvar Relatório
                    </button>
                </div>
            </div>

        </div>
        {% endif %}

        {% if tem_perm('prog_consultar_relatorios') %}
        <div id="view-prog-consultar" class="prog-card-main" {% if tem_perm('prog_gerar_relatorio') %}hidden{% endif %}>
            <div class="prog-header">
                <div class="prog-header-left">
                    <div class="prog-header-icon">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="4" width="18" height="18" rx="2"></rect>
                            <line x1="16" y1="2" x2="16" y2="6"></line>
                            <line x1="8" y1="2" x2="8" y2="6"></line>
                            <line x1="3" y1="10" x2="21" y2="10"></line>
                        </svg>
                    </div>
                    <div>
                        <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                            <h2 class="prog-title">Consultar Relatórios</h2>
                            <span class="prog-sync-pill">
                                <span class="prog-sync-dot"></span>
                                <span>Tempo real ativo</span>
                            </span>
                        </div>
                        <p class="prog-subtitle">Selecione uma pasta pela data e clique no cartão do setor para visualizar o relatório completo</p>
                    </div>
                </div>

                <div class="prog-header-actions">
                    <select id="filtro-bento-he-status" class="prog-input-pill" style="width: 190px; padding: 8px 12px; font-size: 0.82rem;" onchange="filtrarBentoRelatoriosProg()">
                        <option value="TODOS">HE: Todos os status</option>
                        <option value="RESPONDIDAS">HE: Respondidas (Aprov/Rec)</option>
                        <option value="PENDENTE">HE: Em Análise</option>
                        <option value="APROVADA">HE: Aprovadas</option>
                        <option value="RECUSADA">HE: Recusadas</option>
                    </select>
                    <select id="filtro-bento-turno" class="prog-input-pill" style="width: 140px; padding: 8px 12px; font-size: 0.82rem;" onchange="filtrarBentoRelatoriosProg()">
                        <option value="TODOS">Todos turnos</option>
                        <option value="DIURNO">Diurno</option>
                        <option value="NOTURNO">Noturno</option>
                    </select>
                    <input
                        type="text"
                        id="filtro-bento-relatorios"
                        class="prog-input-pill"
                        style="width: 200px; padding: 8px 14px; font-size: 0.82rem;"
                        placeholder="Filtrar data ou unidade..."
                        oninput="filtrarBentoRelatoriosProg()"
                    >
                    {% if tem_perm('prog_gerar_relatorio') %}
                    <button type="button" class="btn btn-primary" onclick="alternarVisaoProgramacao('GERAR')">
                        + Novo Relatório
                    </button>
                    {% endif %}
                </div>
            </div>

            <div id="banner-notificacao-he-respondida" style="display:none; margin-top:14px; margin-bottom:14px; padding:12px 16px; border-radius:14px; background:#eff6ff; border:1.5px solid #93c5fd; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                <div style="display:flex; align-items:center; gap:10px; font-size:0.84rem; color:#1e3a8a;">
                    <span style="display:inline-flex; align-items:center; justify-content:center; width:28px; height:28px; border-radius:50%; background:#2563eb; color:#ffffff; font-weight:800;">!</span>
                    <span id="lbl-notificacao-he-respondida">--</span>
                </div>
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                    <button type="button" class="btn btn-primary btn-sm" onclick="document.getElementById('filtro-bento-he-status').value='RESPONDIDAS'; filtrarBentoRelatoriosProg();">
                        Ver Respondidas
                    </button>
                    <button type="button" class="btn btn-outline btn-sm" onclick="marcarRespostasHEComoVistas()">
                        Marcar como lidas
                    </button>
                </div>
            </div>

            <div id="grid-bento-relatorios-prog">
                <div class="pasta-cards-grid">
                    <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-line" style="width:80%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
                    <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-line" style="width:80%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
                    <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-line" style="width:80%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
                </div>
            </div>
        </div>
        {% endif %}

    </div>
</section>

<div id="modal-detalhe-relatorio-prog" class="modal-backdrop" onclick="fecharModalDetalheRelatorioProg()">
    <div class="modal-card modal-lg" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="det-rel-titulo">Relatório Assistencial</h3>
                <div class="modal-info" id="det-rel-subtitulo">--</div>
            </div>
            <div style="display:flex; gap:8px;">
                {% if tem_perm('prog_gerar_relatorio') %}
                <button type="button" class="btn btn-outline btn-sm" id="btn-det-rel-editar">Editar no Formulário</button>
                {% endif %}
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalDetalheRelatorioProg()">Fechar</button>
            </div>
        </div>

        <div class="modal-body-scroll" id="det-rel-conteudo"></div>
    </div>
</div>

<script>
    const OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE = [
        "Selecionar justificativa",
        "Ausência de colaborador",
        "Licença médica de até 15 dias",
        "Licença médica superior a 15 dias",
        "Vaga não substituída",
        "Aumento da demanda do setor",
        "Outro"
    ];

    const OPCOES_JUSTIFICATIVA_EMPRESTIMO = [
        "Selecionar justificativa",
        "Sobra de colaborador",
        "Redução de ocupação",
        "Outro"
    ];

    const SVG_USER_PLUS = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="8.5" cy="7" r="4"></circle><line x1="20" y1="8" x2="20" y2="14"></line><line x1="23" y1="11" x2="17" y2="11"></line></svg>`;
    const SVG_CHECK_CIRCLE = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>`;

    let progAprovadoresHoraExtra = [];
    let progStepAtual = 1;
    let progSubstep3Atual = 1;
    let progTurnoAtual = "";
    let progTodasUnidadesCenso = [];
    let progPacientesInternadosAtual = 0;
    let progRemanejamentosLista = [];
    let progEnfermeirosSelecionados = [];
    let progRelatoriosAnterioresCache = [];
    let pastasAbertasProg = new Set();
    let primeiraCargaPastasProg = true;
    let timerBuscaEnfermeiroProg = null;
    let _abortControllerProgCtx = null;
    let _timerRealtimeBentoProg = null;
    let _ultimoHashBentoProg = "";
    let _mapaStatusHEConhecido = null;

    const STORAGE_KEY_HE_VISTAS = "funfarme_he_respostas_vistas_v1";

    const PROG_STEPS_META = {
        1: { titulo: "Etapa 1 de 4 • Unidade e Turno", pct: 25 },
        2: { titulo: "Etapa 2 de 4 • Equipe e Leitos", pct: 50 },
        3: { titulo: "Etapa 3 de 4 • Readequação e Solicitação HE", pct: 75 },
        4: { titulo: "Etapa 4 de 4 • Resumo", pct: 100 },
    };

    function _normProg(valor) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(valor);
        }
        return String(valor || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _escaparHtmlProg(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _setTextSafe(id, texto) {
        const el = document.getElementById(id);
        if (el) el.innerText = texto;
    }

    function _obterChavesRespostasVistas() {
        try {
            const raw = localStorage.getItem(STORAGE_KEY_HE_VISTAS);
            const arr = raw ? JSON.parse(raw) : [];
            return new Set(Array.isArray(arr) ? arr : []);
        } catch (_) {
            return new Set();
        }
    }

    function _salvarChavesRespostasVistas(setChaves) {
        try {
            localStorage.setItem(STORAGE_KEY_HE_VISTAS, JSON.stringify(Array.from(setChaves).slice(-300)));
        } catch (_) {}
    }

    function _extrairRespostasHE(relatorios) {
        const respostas = [];
        (relatorios || []).forEach(r => {
            const sol = r.solicitacao_hora_extra;
            if (!sol) return;
            const itens = Array.isArray(sol.justificativas) && sol.justificativas.length
                ? sol.justificativas
                : [{ numero: "01", status: sol.status, justificativa: "" }];

            itens.forEach((it, idx) => {
                const st = String(it.status || sol.status || "PENDENTE").toUpperCase();
                const num = String(it.numero || String(idx + 1).padStart(2, "0")).padStart(2, "0");
                const chave = `${sol.id}:${num}:${st}`;
                respostas.push({
                    chave,
                    sol_id: sol.id,
                    numero: num,
                    status: st,
                    unidade: r.nome_unidade,
                    data_br: r.data_br,
                    turno: r.turno,
                    aprovador: it.respondido_por || sol.respondido_por || sol.aprovador_nome || "Aprovador",
                });
            });
        });
        return respostas;
    }

    function _atualizarNotificacoesRespostasHE(relatorios, notificarNovas = false) {
        const todas = _extrairRespostasHE(relatorios);
        const respondidas = todas.filter(x => x.status === "APROVADA" || x.status === "RECUSADA");
        const vistas = _obterChavesRespostasVistas();
        const naoVistas = respondidas.filter(x => !vistas.has(x.chave));

        if (notificarNovas && _mapaStatusHEConhecido instanceof Map) {
            naoVistas.forEach(item => {
                const idUnicoItem = `${item.sol_id}:${item.numero}`;
                const stAnterior = _mapaStatusHEConhecido.get(idUnicoItem);
                if (stAnterior === "PENDENTE" || stAnterior === undefined) {
                    const acaoTxt = item.status === "APROVADA" ? "APROVADA" : "RECUSADA";
                    mostrarToast(
                        `Solicitação HE ${item.numero} (${item.unidade} • ${item.data_br}) foi ${acaoTxt} por ${item.aprovador}!`,
                        item.status === "RECUSADA"
                    );
                }
            });
        }

        const novoMapa = new Map();
        todas.forEach(item => novoMapa.set(`${item.sol_id}:${item.numero}`, item.status));
        _mapaStatusHEConhecido = novoMapa;

        const qtdNovas = naoVistas.length;
        ["badge-nav-prog-pai", "badge-nav-prog-consultar", "badge-btn-consultar-inline"].forEach(id => {
            const el = document.getElementById(id);
            if (!el) return;
            if (qtdNovas > 0) {
                el.innerText = qtdNovas;
                el.style.display = "inline-block";
            } else {
                el.style.display = "none";
            }
        });

        const banner = document.getElementById("banner-notificacao-he-respondida");
        const lblBanner = document.getElementById("lbl-notificacao-he-respondida");
        if (banner && lblBanner) {
            if (qtdNovas > 0) {
                const aprovCount = naoVistas.filter(x => x.status === "APROVADA").length;
                const recCount = naoVistas.filter(x => x.status === "RECUSADA").length;
                const resumoPartes = [];
                if (aprovCount > 0) resumoPartes.push(`${aprovCount} aprovada(s)`);
                if (recCount > 0) resumoPartes.push(`${recCount} recusada(s)`);
                lblBanner.innerHTML = `Você possui <strong>${qtdNovas} resposta(s)</strong> de Solicitação de Hora Extra (${resumoPartes.join(" • ")}).`;
                banner.style.display = "flex";
            } else {
                banner.style.display = "none";
            }
        }
    }

    function marcarRespostasHEComoVistas() {
        const vistas = _obterChavesRespostasVistas();
        _extrairRespostasHE(progRelatoriosAnterioresCache)
            .filter(x => x.status === "APROVADA" || x.status === "RECUSADA")
            .forEach(x => vistas.add(x.chave));
        _salvarChavesRespostasVistas(vistas);
        _atualizarNotificacoesRespostasHE(progRelatoriosAnterioresCache, false);
    }

    function marcarErroCampo(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (!el) return;
        el.classList.remove("prog-field-error");
        void el.offsetWidth;
        el.classList.add("prog-field-error");
        if (typeof el.focus === "function") el.focus();
    }

    function limparErroCampo(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (el) el.classList.remove("prog-field-error");
    }

    function limparTodosErrosCampos() {
        document.querySelectorAll(".prog-field-error").forEach(el => el.classList.remove("prog-field-error"));
    }

    function formatarDecimalBR(valor) {
        return Number(valor || 0).toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    function obterPacientesInternadosEfetivo() {
        if (progPacientesInternadosAtual > 0) {
            return progPacientesInternadosAtual;
        }
        return Math.max(0, parseInt(document.getElementById("prog-pacientes-internados-manual")?.value || "0", 10));
    }

    function atualizarVisibilidadePacientesManual() {
        const boxManual = document.getElementById("box-pacientes-manual-step2");
        const lblCenso = document.getElementById("lbl-censo-step2-info");
        const precisaManual = progPacientesInternadosAtual <= 0;

        if (boxManual) {
            boxManual.style.display = precisaManual ? "block" : "none";
        }
        if (lblCenso) {
            lblCenso.innerText = progPacientesInternadosAtual > 0
                ? `Censo MV: ${progPacientesInternadosAtual} internados`
                : "Censo MV: 0 internados (preenchimento manual)";
        }
    }

    function aplicarVisibilidadeTurnoNoturno() {
        const isNoturno = progTurnoAtual === "NOTURNO";
        const box6h = document.getElementById("box-aux-6h-diurno");
        const inp6m = document.getElementById("prog-aux-6h-manha");
        const inp6t = document.getElementById("prog-aux-6h-tarde");

        if (box6h) {
            box6h.style.display = isNoturno ? "none" : "grid";
        }
        if (isNoturno) {
            if (inp6m) inp6m.value = "0";
            if (inp6t) inp6t.value = "0";
        }

        const cardRes6m = document.getElementById("card-resumo-6hm");
        const cardRes6t = document.getElementById("card-resumo-6ht");
        if (cardRes6m) cardRes6m.style.display = isNoturno ? "none" : "block";
        if (cardRes6t) cardRes6t.style.display = isNoturno ? "none" : "block";
    }

    function obterTotalAuxiliaresStep2() {
        const v12 = Math.max(0, parseInt(document.getElementById("prog-aux-12h")?.value || "0", 10));
        if (progTurnoAtual === "NOTURNO") {
            return v12;
        }
        const v6m = Math.max(0, parseInt(document.getElementById("prog-aux-6h-manha")?.value || "0", 10));
        const v6t = Math.max(0, parseInt(document.getElementById("prog-aux-6h-tarde")?.value || "0", 10));
        return v12 + v6m + v6t;
    }

    function atualizarTotalAuxiliaresStep2() {
        const total = obterTotalAuxiliaresStep2();
        _setTextSafe("lbl-total-aux-step2", total);
        recalcularIndicadoresProgramacao();
    }

    function _parsearBlocosObservacaoSalva(obsRaw) {
        const partes = (obsRaw || "").split("|").map(s => s.trim()).filter(Boolean);
        const res = {
            enfermeiro: "",
            enfermeirosLista: [],
            horaExtra: "",
            movimentacoes: "",
            obsLivre: [],
        };

        for (const p of partes) {
            if (p.startsWith("Enfermeiro(a):")) {
                const enfStr = p.replace("Enfermeiro(a):", "").trim();
                res.enfermeiro = enfStr;
                enfStr.split(",").forEach((item, idx) => {
                    const pedacos = item.trim().split(" - ");
                    if (pedacos.length >= 2) {
                        res.enfermeirosLista.push({
                            id: -(idx + 1),
                            cracha: pedacos[0].trim(),
                            nome: pedacos.slice(1).join(" - ").trim(),
                            centro_custo: "",
                        });
                    }
                });
            } else if (p.startsWith("Hora Extra") || p.startsWith("Solicitação Hora Extra")) {
                res.horaExtra = p;
            } else if (p.startsWith("Movimentações:")) {
                res.movimentacoes = p.replace("Movimentações:", "").trim();
            } else if (p.startsWith("Obs:")) {
                const limpo = p.replace(/^Obs:\s*/i, "").trim();
                if (limpo && !limpo.startsWith("Enfermeiro(a):")) {
                    res.obsLivre.push(limpo);
                }
            } else if (!p.startsWith("Composição:") && !p.startsWith("Novos (") && !p.startsWith("[Rascunho automático")) {
                res.obsLivre.push(p);
            }
        }
        return res;
    }

    function _formatarCondutaRecusaCurta(item) {
        const cond = String(item?.conduta_recusa || "").trim().toUpperCase();
        const orig = String(item?.unidade_origem_remanejamento || "").trim();
        const parecer = String(item?.motivo_resposta || "").trim();

        if (cond === "REDIVIDIR_SETOR" || parecer.includes("Redividir")) {
            return "Redividir setor";
        }
        if (cond === "REMANEJAMENTO_SETORES" || orig || parecer.includes("Remanejar")) {
            const setor = orig || parecer.replace(/^.*Remanejar colaborador de:\s*/i, "").split("•")[0].trim();
            return setor ? `Remanejar de ${setor}` : "Remanejar entre setores";
        }
        return parecer ? parecer.slice(0, 34) : "Recusada";
    }

    function _formatarCondutaRecusaDetalhada(item) {
        const cond = String(item?.conduta_recusa || "").trim().toUpperCase();
        const orig = String(item?.unidade_origem_remanejamento || "").trim();
        const parecer = String(item?.motivo_resposta || "").trim();

        if (cond === "REDIVIDIR_SETOR" || parecer.includes("Redividir")) {
            return "Hora Extra Recusada • Redividir equipe no setor";
        }
        if (cond === "REMANEJAMENTO_SETORES" || orig || parecer.includes("Remanejar")) {
            const setor = orig || parecer.replace(/^.*Remanejar colaborador de:\s*/i, "").split("•")[0].trim();
            return setor
                ? `Hora Extra Recusada • Remanejar colaborador do CC/Unidade de saída: ${setor}`
                : "Hora Extra Recusada • Remanejar colaborador entre setores";
        }
        if (parecer) {
            return `Hora Extra Recusada • Orientação: ${parecer}`;
        }
        return "Hora Extra Recusada";
    }

    function atualizarPreviewObservacaoResumo() {
        const txt = (document.getElementById("prog-observacao")?.value || "").trim();
        _setTextSafe("lbl-preview-obs-resumo", txt || "Nenhuma observação adicional digitada.");
    }

    function aoMudarTemColabNovos() {
        const val = document.querySelector('input[name="prog_tem_novos"]:checked')?.value || "0";
        const box = document.getElementById("box-colaboradores-novos");
        if (!box) return;
        if (val === "1") {
            box.style.display = "block";
            renderizarCamposColabNovos();
        } else {
            box.style.display = "none";
            const grid = document.getElementById("grid-inputs-colab-novos");
            if (grid) grid.innerHTML = "";
            _setTextSafe("lbl-total-pac-novos", "0 pacientes");
        }
    }

    function renderizarCamposColabNovos(valoresAnteriores = null) {
        const qtd = Math.min(20, Math.max(1, parseInt(document.getElementById("prog-qtd-colab-novos")?.value || "1", 10)));
        const grid = document.getElementById("grid-inputs-colab-novos");
        if (!grid) return;

        const valoresAtuais = valoresAnteriores || Array.from(grid.querySelectorAll("input[data-colab-novo-idx]")).map(inp => inp.value);

        grid.innerHTML = Array.from({ length: qtd }, (_, i) => {
            const num = String(i + 1).padStart(2, "0");
            const valPrevio = valoresAtuais[i] !== undefined ? valoresAtuais[i] : "";
            return `
                <div style="background:#ffffff; border:1.5px solid #cbd5e1; border-radius:14px; padding:12px 14px;">
                    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:8px;">
                        <span style="font-size:0.82rem; font-weight:800; color:#0f172a;">Colaborador Novo ${num}</span>
                        <span style="font-size:0.68rem; font-weight:700; color:#059669; background:#ecfdf5; padding:2px 8px; border-radius:999px;">Em integração</span>
                    </div>
                    <label for="inp-colab-novo-${i}" style="display:block; font-size:0.75rem; font-weight:600; color:#475569; margin-bottom:5px;">
                        Pacientes sob responsabilidade *
                    </label>
                    <input
                        type="number"
                        id="inp-colab-novo-${i}"
                        data-colab-novo-idx="${i}"
                        class="prog-input-pill"
                        style="padding: 8px 12px; font-size:0.88rem;"
                        min="1"
                        step="1"
                        value="${_escaparHtmlProg(valPrevio)}"
                        placeholder="Ex: 2"
                        oninput="limparErroCampo(this); atualizarSomaPacientesColabNovos()"
                    >
                </div>
            `;
        }).join("");

        atualizarSomaPacientesColabNovos();
    }

    function atualizarSomaPacientesColabNovos() {
        const inputs = document.querySelectorAll("#grid-inputs-colab-novos input[data-colab-novo-idx]");
        let total = 0;
        inputs.forEach(inp => {
            total += Math.max(0, parseInt(inp.value || "0", 10));
        });
        _setTextSafe("lbl-total-pac-novos", `${total} ${total === 1 ? "paciente" : "pacientes"}`);
        return total;
    }

    function obterDetalheColabNovos() {
        const temNovos = document.querySelector('input[name="prog_tem_novos"]:checked')?.value === "1";
        if (!temNovos) return { tem_novos: false, lista: [], total_pacientes: 0 };

        const inputs = Array.from(document.querySelectorAll("#grid-inputs-colab-novos input[data-colab-novo-idx]"));
        const lista = inputs.map((inp, idx) => ({
            colaborador: idx + 1,
            pacientes: Math.max(0, parseInt(inp.value || "0", 10)),
            input_id: inp.id,
        }));
        const totalPac = lista.reduce((acc, item) => acc + item.pacientes, 0);
        return { tem_novos: true, lista, total_pacientes: totalPac };
    }

    function renderizarBannerMovimentacoesIntegradas() {
        const banner = document.getElementById("banner-mov-integrada-previa");
        const listaEl = document.getElementById("lista-mov-integrada-previa");
        if (!banner || !listaEl) return;

        const integradas = progRemanejamentosLista.filter(r => r.origem_integrada);
        if (!integradas.length) {
            banner.style.display = "none";
            listaEl.innerHTML = "";
            return;
        }

        banner.style.display = "block";
        listaEl.innerHTML = integradas.map(r => {
            const isEmp = r.tipo === "EMPRESTIMO";
            const acaoTxt = isEmp
                ? `Débito automático (Empréstimo de -${r.quantidade} colab.) para`
                : `Crédito automático (Recebimento de +${r.quantidade} colab.) vindo de`;
            return `
                <div style="background:#ffffff; border:1px solid #bfdbfe; border-radius:8px; padding:6px 10px; font-size:0.79rem;">
                    • ${acaoTxt} <strong>${_escaparHtmlProg(r.unidade_contraparte)}</strong>
                    ${r.justificativa ? `<span style="color:#475569;">(${_escaparHtmlProg(r.justificativa)})</span>` : ""}
                </div>
            `;
        }).join("");
    }

    function irParaSubstep3(sub) {
        progSubstep3Atual = sub;
        const pane31 = document.getElementById("prog-substep-3-1");
        const pane32 = document.getElementById("prog-substep-3-2");
        if (pane31) pane31.style.display = sub === 1 ? "block" : "none";
        if (pane32) pane32.style.display = sub === 2 ? "block" : "none";

        if (sub === 1) {
            _setTextSafe("lbl-step3-subtitulo", "Etapa 3.1 • Necessidade de Readequação da Equipe");
            _setTextSafe("badge-step3-subetapa", "Passo 1 de 2 • Readequação");
            _setTextSafe("lbl-prog-step-pct", "75% concluído");
            const barraFill = document.getElementById("barra-prog-step-fill");
            if (barraFill) barraFill.style.width = "75%";
            renderizarBannerMovimentacoesIntegradas();
        } else {
            _setTextSafe("lbl-step3-subtitulo", "Etapa 3.2 • Solicitação de Hora Extra");
            _setTextSafe("badge-step3-subetapa", "Passo 2 de 2 • Solicitação HE");
            _setTextSafe("lbl-prog-step-pct", "88% concluído");
            const barraFill = document.getElementById("barra-prog-step-fill");
            if (barraFill) barraFill.style.width = "88%";
            garantirAprovadoresHoraExtraCarregados();
        }
    }

    function voltarEscolhaTipoRemanejamento() {
        progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();

        document.querySelectorAll('input[name="prog_tipo_rem_mov"]').forEach(r => { r.checked = false; });

        const perg31 = document.getElementById("prog-substep-3-1-pergunta");
        const boxSelTipo = document.getElementById("box-selecao-tipo-mov");
        const boxQtd = document.getElementById("box-qtd-cards-remanejamento");

        if (perg31) perg31.style.display = "block";
        if (boxSelTipo) boxSelTipo.style.display = "block";
        if (boxQtd) boxQtd.style.display = "none";
    }

    function aoMudarHouveRemanejamento() {
        const val = document.querySelector('input[name="prog_houve_remanejamento"]:checked')?.value || "NAO";
        const boxConfig = document.getElementById("box-config-remanejamento");
        const boxSelTipo = document.getElementById("box-selecao-tipo-mov");
        const boxQtd = document.getElementById("box-qtd-cards-remanejamento");

        if (val === "SIM") {
            if (boxConfig) boxConfig.style.display = "block";
            if (boxSelTipo) boxSelTipo.style.display = "block";
            if (boxQtd) boxQtd.style.display = "none";
            renderizarListaRemanejamentos();
        } else {
            progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
            if (progRemanejamentosLista.length > 0) {
                if (boxConfig) boxConfig.style.display = "block";
                if (boxSelTipo) boxSelTipo.style.display = "none";
                if (boxQtd) boxQtd.style.display = "none";
            } else if (boxConfig) {
                boxConfig.style.display = "none";
            }
            renderizarListaRemanejamentos();
            recalcularIndicadoresProgramacao();
        }
    }

    function aoMudarTipoMovRemanejamento() {
        limparErroCampo("grid-tipo-mov-rem");
        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        if (!tipoMov) return;

        progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();

        const perg31 = document.getElementById("prog-substep-3-1-pergunta");
        const boxSelTipo = document.getElementById("box-selecao-tipo-mov");
        const boxQtd = document.getElementById("box-qtd-cards-remanejamento");
        const badgeTipo = document.getElementById("badge-tipo-rem-ativo");

        if (perg31) perg31.style.display = "none";
        if (boxSelTipo) boxSelTipo.style.display = "none";
        if (boxQtd) boxQtd.style.display = "block";

        if (badgeTipo) {
            if (tipoMov === "EMPRESTIMO") {
                badgeTipo.className = "status-pill pill-expirado";
                badgeTipo.innerText = "Empréstimo de Colaboradores (Débito aqui • Crédito no destino)";
            } else {
                badgeTipo.className = "status-pill pill-analisada";
                badgeTipo.innerText = "Recebimento de Colaboradores (Crédito aqui • Débito na origem)";
            }
        }

        _setTextSafe(
            "lbl-qtd-colab-rem",
            tipoMov === "EMPRESTIMO"
                ? "Quantidade de colaboradores emprestados *"
                : "Quantidade de colaboradores recebidos *"
        );
        renderizarCardsColaboradoresRem();
    }

    function renderizarCardsColaboradoresRem() {
        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        const container = document.getElementById("container-cards-colaboradores-rem");
        if (!container || !tipoMov) return;

        const qtd = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-colab-rem")?.value || "1", 10)));
        const isEmp = tipoMov === "EMPRESTIMO";
        const atualUnidade = document.getElementById("prog-select-unidade")?.value || "";
        const opcoesCC = progTodasUnidadesCenso
            .filter(u => u.nome_unidade !== atualUnidade)
            .map(u => `<option value="${_escaparHtmlProg(u.nome_unidade)}">${_escaparHtmlProg(u.nome_unidade)}</option>`)
            .join("");

        const opcoesJust = isEmp ? OPCOES_JUSTIFICATIVA_EMPRESTIMO : OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE;
        const tituloCard = isEmp ? "Empréstimo" : "Recebimento";
        const labelCC = isEmp ? "Centro de Custo / Unidade de destino *" : "Centro de Custo / Unidade de origem *";
        const labelJust = isEmp ? "Justificativa de empréstimo *" : "Justificativa de recebimento *";
        const corBorda = isEmp ? "#fecaca" : "#a7f3d0";
        const btnStateClass = isEmp ? "btn-state-out" : "btn-state-in";
        const textoBtn = isEmp ? "Adicionar Colaborador Emprestado" : "Adicionar Colaborador Recebido";

        container.innerHTML = Array.from({ length: qtd }, (_, i) => {
            const num = String(i + 1).padStart(2, "0");
            const optionsJustHtml = opcoesJust
                .map((op, idx) => `<option value="${_escaparHtmlProg(op)}" ${idx === 0 ? "selected" : ""}>${_escaparHtmlProg(op)}</option>`)
                .join("");

            return `
                <div id="card-rem-colab-${i}" style="background:#ffffff; border:1.5px solid ${corBorda}; border-radius:14px; padding:14px 16px;">
                    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:10px;">
                        <strong style="font-size:0.88rem; color:#0f172a;">Colaborador ${num} • ${tituloCard}</strong>
                        <span id="status-card-rem-${i}" style="font-size:0.72rem; font-weight:700; color:#64748b;">Pendente</span>
                    </div>

                    <div class="prog-grid-2-step2" style="margin-bottom: 10px;">
                        <div class="prog-field">
                            <label for="sel-cc-rem-colab-${i}">${labelCC}</label>
                            <select id="sel-cc-rem-colab-${i}" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this)">
                                <option value="">Selecione a unidade...</option>
                                ${opcoesCC}
                            </select>
                        </div>

                        <div class="prog-field">
                            <label for="sel-just-rem-colab-${i}">${labelJust}</label>
                            <select id="sel-just-rem-colab-${i}" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this); aoMudarSelectJustColabRem(${i})">
                                ${optionsJustHtml}
                            </select>
                        </div>
                    </div>

                    <div id="outro-wrap-rem-colab-${i}" style="display:none; margin-bottom: 10px;">
                        <textarea
                            id="outro-txt-rem-colab-${i}"
                            class="textarea-control"
                            style="min-height:66px;"
                            placeholder="Descreva o motivo (mínimo 10 caracteres)..."
                            oninput="limparErroCampo(this)"
                        ></textarea>
                    </div>

                    <button
                        type="button"
                        id="btn-add-card-rem-${i}"
                        class="prog-card-action-btn ${btnStateClass}"
                        onclick="confirmarCardColaboradorRem(${i})"
                    >
                        ${SVG_USER_PLUS}
                        <span>${textoBtn} ${num}</span>
                    </button>
                </div>
            `;
        }).join("");
    }

    function aoMudarSelectJustColabRem(idx) {
        const val = document.getElementById(`sel-just-rem-colab-${idx}`)?.value || "";
        const wrapOutro = document.getElementById(`outro-wrap-rem-colab-${idx}`);
        if (wrapOutro) {
            wrapOutro.style.display = val === "Outro" ? "block" : "none";
        }
    }

    function confirmarCardColaboradorRem(idx) {
        const num = String(idx + 1).padStart(2, "0");
        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        if (!tipoMov) {
            marcarErroCampo("grid-tipo-mov-rem");
            mostrarToast("Selecione o tipo de readequação (Emprestar ou Receber).", true);
            return;
        }

        const selCC = document.getElementById(`sel-cc-rem-colab-${idx}`);
        const ccUnidade = (selCC?.value || "").trim();
        if (!ccUnidade) {
            marcarErroCampo(selCC);
            mostrarToast(`Colaborador ${num}: selecione o Centro de Custo / Unidade.`, true);
            return;
        }

        const selJust = document.getElementById(`sel-just-rem-colab-${idx}`);
        const justSel = selJust?.value || "Selecionar justificativa";
        if (!justSel || justSel === "Selecionar justificativa") {
            marcarErroCampo(selJust);
            mostrarToast(`Colaborador ${num}: escolha uma justificativa válida antes de adicionar.`, true);
            return;
        }

        let justFinal = justSel;
        if (justSel === "Outro") {
            const txtEl = document.getElementById(`outro-txt-rem-colab-${idx}`);
            const txtOutro = (txtEl?.value || "").trim();
            if (txtOutro.length <= 10) {
                marcarErroCampo(txtEl);
                mostrarToast(`Colaborador ${num}: descreva a justificativa 'Outro' com mais de 10 caracteres.`, true);
                return;
            }
            justFinal = `Outro: ${txtOutro}`;
        }

        progRemanejamentosLista = progRemanejamentosLista.filter(item => item.card_idx !== idx || item.origem_integrada);
        progRemanejamentosLista.push({
            card_idx: idx,
            colaborador_num: num,
            tipo: tipoMov,
            quantidade: 1,
            unidade_contraparte: ccUnidade,
            justificativa: justFinal,
            origem_integrada: false,
        });

        const badgeSt = document.getElementById(`status-card-rem-${idx}`);
        if (badgeSt) {
            badgeSt.innerText = "✓ Confirmado";
            badgeSt.style.color = "#1d4ed8";
        }
        const btnCard = document.getElementById(`btn-add-card-rem-${idx}`);
        if (btnCard) {
            btnCard.classList.add("btn-state-confirmed");
            btnCard.innerHTML = `${SVG_CHECK_CIRCLE}<span>Colaborador ${num} Adicionado</span>`;
        }

        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();
        mostrarToast(`Colaborador ${num} adicionado com sucesso!`);
    }

    function avancarSubstep3ParaHoraExtra() {
        const houveRem = document.querySelector('input[name="prog_houve_remanejamento"]:checked')?.value || "NAO";
        if (houveRem === "NAO") {
            progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
            renderizarListaRemanejamentos();
            recalcularIndicadoresProgramacao();
            irParaSubstep3(2);
            return;
        }

        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        if (!tipoMov) {
            marcarErroCampo("grid-tipo-mov-rem");
            mostrarToast("Selecione se a readequação foi Emprestar ou Receber.", true);
            return;
        }

        const qtdEsperada = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-colab-rem")?.value || "1", 10)));
        const propriosConfirmados = progRemanejamentosLista.filter(x => !x.origem_integrada);
        if (propriosConfirmados.length < qtdEsperada) {
            for (let i = 0; i < qtdEsperada; i++) {
                if (!propriosConfirmados.some(x => x.card_idx === i)) {
                    marcarErroCampo(`card-rem-colab-${i}`);
                    break;
                }
            }
            mostrarToast(`Confirme todos os ${qtdEsperada} colaborador(es) antes de avançar.`, true);
            return;
        }

        irParaSubstep3(2);
    }

    function voltarParaSubstep3Remanejamento() {
        irParaSubstep3(1);
    }

    async function garantirAprovadoresHoraExtraCarregados(usuarioIdPreSelecionado = "") {
        const sel = document.getElementById("prog-he-select-autorizador");
        if (!sel) return;

        try {
            const res = await fetch("/api/aprovadores-hora-extra", { cache: "no-store" });
            const d = await res.json();
            if (d.sucesso) {
                progAprovadoresHoraExtra = d.aprovadores || [];
            }
        } catch (_) {}

        const valorAtual = usuarioIdPreSelecionado || sel.value || "";
        sel.innerHTML = '<option value="">Selecione o gestor aprovador...</option>' +
            progAprovadoresHoraExtra.map(ap =>
                `<option value="${_escaparHtmlProg(ap.usuario_id)}" data-nome="${_escaparHtmlProg(ap.nome)}">${_escaparHtmlProg(ap.label)}</option>`
            ).join("");

        if (valorAtual) {
            sel.value = String(valorAtual);
        }
    }

    async function aoMudarHouveHoraExtra() {
        const val = document.querySelector('input[name="prog_houve_he"]:checked')?.value || "NAO";
        const boxHE = document.getElementById("prog-box-hora-extra");
        if (val === "SIM") {
            await garantirAprovadoresHoraExtraCarregados();
            if (boxHE) boxHE.style.display = "block";
            renderizarCardsHorasExtras();
        } else {
            if (boxHE) boxHE.style.display = "none";
        }
        recalcularIndicadoresProgramacao();
    }

    function renderizarCardsHorasExtras(justificativasPrevias = null) {
        const container = document.getElementById("container-cards-horas-extras");
        if (!container) return;

        const qtd = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-horas-extras")?.value || "1", 10)));
        const optionsJustHtml = OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE
            .map((op, idx) => `<option value="${_escaparHtmlProg(op)}" ${idx === 0 ? "selected" : ""}>${_escaparHtmlProg(op)}</option>`)
            .join("");

        container.innerHTML = Array.from({ length: qtd }, (_, i) => {
            const num = String(i + 1).padStart(2, "0");
            return `
                <div style="background:#ffffff; border:1px solid #bfdbfe; border-radius:12px; padding:12px 14px;">
                    <div class="prog-field">
                        <label for="sel-just-he-item-${i}" style="color:#1e3a8a; font-weight:800;">
                            Justificativa Solicitação HE ${num} *
                        </label>
                        <select id="sel-just-he-item-${i}" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this); aoMudarSelectJustHEItem(${i})">
                            ${optionsJustHtml}
                        </select>
                    </div>
                    <div id="outro-wrap-he-item-${i}" style="display:none; margin-top:8px;">
                        <textarea
                            id="outro-txt-he-item-${i}"
                            class="textarea-control"
                            style="min-height:66px;"
                            placeholder="Descreva o motivo da solicitação de Hora Extra ${num} (mínimo 10 caracteres)..."
                            oninput="limparErroCampo(this)"
                        ></textarea>
                    </div>
                </div>
            `;
        }).join("");

        if (Array.isArray(justificativasPrevias)) {
            justificativasPrevias.forEach((it, i) => {
                const selEl = document.getElementById(`sel-just-he-item-${i}`);
                if (!selEl) return;
                const jTxt = String(it.justificativa || "");
                if (jTxt.startsWith("Outro:")) {
                    selEl.value = "Outro";
                    aoMudarSelectJustHEItem(i);
                    const txtEl = document.getElementById(`outro-txt-he-item-${i}`);
                    if (txtEl) txtEl.value = jTxt.replace(/^Outro:\s*/i, "");
                } else if (OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE.includes(jTxt)) {
                    selEl.value = jTxt;
                }
            });
        }

        recalcularIndicadoresProgramacao();
    }

    function aoMudarSelectJustHEItem(idx) {
        const val = document.getElementById(`sel-just-he-item-${idx}`)?.value || "";
        const wrapOutro = document.getElementById(`outro-wrap-he-item-${idx}`);
        if (wrapOutro) {
            wrapOutro.style.display = val === "Outro" ? "block" : "none";
        }
    }

    function obterDadosHoraExtraStep3() {
        const houveHE = document.querySelector('input[name="prog_houve_he"]:checked')?.value || "NAO";
        if (houveHE !== "SIM") return { ativo: false, quantidade: 0, itens: [] };

        const selAut = document.getElementById("prog-he-select-autorizador");
        const usuarioIdStr = (selAut?.value || "").trim();
        if (!usuarioIdStr) {
            return { ativo: true, campo_erro: "prog-he-select-autorizador", erro: "Selecione para qual gestor você deseja solicitar a Hora Extra." };
        }
        const optSelecionada = selAut.options[selAut.selectedIndex];
        const nomeAut = optSelecionada?.getAttribute("data-nome") || optSelecionada?.text || "";

        const qtd = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-horas-extras")?.value || "1", 10)));
        const itens = [];

        for (let i = 0; i < qtd; i++) {
            const num = String(i + 1).padStart(2, "0");
            const selJust = document.getElementById(`sel-just-he-item-${i}`);
            const justSel = selJust?.value || "Selecionar justificativa";
            if (!justSel || justSel === "Selecionar justificativa") {
                return { ativo: true, campo_erro: `sel-just-he-item-${i}`, erro: `Hora Extra ${num}: escolha uma justificativa válida antes de continuar.` };
            }
            let justFinal = justSel;
            if (justSel === "Outro") {
                const txtEl = document.getElementById(`outro-txt-he-item-${i}`);
                const txtOutro = (txtEl?.value || "").trim();
                if (txtOutro.length <= 10) {
                    return { ativo: true, campo_erro: `outro-txt-he-item-${i}`, erro: `Hora Extra ${num}: descreva o motivo 'Outro' com mais de 10 caracteres.` };
                }
                justFinal = `Outro: ${txtOutro}`;
            }
            itens.push({ numero: num, justificativa: justFinal });
        }

        return {
            ativo: true,
            aprovador_usuario_id: parseInt(usuarioIdStr, 10),
            autorizador: nomeAut,
            quantidade: qtd,
            itens,
        };
    }

    async function alternarVisaoProgramacao(modo) {
        const viewGerar = document.getElementById("view-prog-gerar");
        const viewConsultar = document.getElementById("view-prog-consultar");

        const podeGerar = Boolean(viewGerar);
        const podeConsultar = Boolean(viewConsultar);

        if (modo === "CONSULTAR" && podeConsultar) {
            if (viewGerar) viewGerar.style.display = "none";
            viewConsultar.hidden = false;
            viewConsultar.style.display = "block";
            _ultimoHashBentoProg = "";
            await carregarBentoRelatoriosProg(false, false);
        } else if (podeGerar) {
            if (viewConsultar) {
                viewConsultar.hidden = true;
                viewConsultar.style.display = "none";
            }
            viewGerar.style.display = "block";
            resetarWizardProgramacao();
            await carregarContextoProgramacao(true);
        } else if (podeConsultar) {
            viewConsultar.hidden = false;
            viewConsultar.style.display = "block";
            _ultimoHashBentoProg = "";
            await carregarBentoRelatoriosProg(false, false);
        }
    }

    async function inicializarProgramacaoAssistencial() {
        await alternarVisaoProgramacao(temPermissaoUI("prog_gerar_relatorio") ? "GERAR" : "CONSULTAR");
    }

    function limparCamposFormularioProgramacao() {
        limparTodosErrosCampos();
        progEnfermeirosSelecionados = [];
        renderizarEnfermeirosSelecionados();

        const idsZerarTexto = ["prog-busca-enfermeiro", "prog-aux-12h", "prog-leitos-fisicos", "prog-observacao"];
        idsZerarTexto.forEach(id => {
            const el = document.getElementById(id);
            if (el) el.value = "";
        });

        const idsZerarZero = ["prog-aux-6h-manha", "prog-aux-6h-tarde", "prog-leitos-bloqueados", "prog-pacientes-internados-manual"];
        idsZerarZero.forEach(id => {
            const el = document.getElementById(id);
            if (el) el.value = "0";
        });

        aplicarVisibilidadeTurnoNoturno();
        atualizarVisibilidadePacientesManual();

        const inpQtdNovos = document.getElementById("prog-qtd-colab-novos");
        if (inpQtdNovos) inpQtdNovos.value = "1";
        const radioNaoNovos = document.querySelector('input[name="prog_tem_novos"][value="0"]');
        if (radioNaoNovos) radioNaoNovos.checked = true;
        aoMudarTemColabNovos();

        progRemanejamentosLista = [];
        renderizarListaRemanejamentos();
        renderizarBannerMovimentacoesIntegradas();
        voltarEscolhaTipoRemanejamento();

        const radioSemRem = document.querySelector('input[name="prog_houve_remanejamento"][value="NAO"]');
        if (radioSemRem) radioSemRem.checked = true;
        aoMudarHouveRemanejamento();

        const selAut = document.getElementById("prog-he-select-autorizador");
        if (selAut) selAut.value = "";
        const inpQtdHE = document.getElementById("prog-qtd-horas-extras");
        if (inpQtdHE) inpQtdHE.value = "1";

        const radioSemHE = document.querySelector('input[name="prog_houve_he"][value="NAO"]');
        if (radioSemHE) radioSemHE.checked = true;
        aoMudarHouveHoraExtra();

        atualizarTotalAuxiliaresStep2();
        atualizarPreviewObservacaoResumo();
    }

    function resetarWizardProgramacao() {
        progTurnoAtual = "";
        document.getElementById("btn-turno-pendente")?.classList.add("active");
        document.getElementById("btn-turno-diurno")?.classList.remove("active");
        document.getElementById("btn-turno-noturno")?.classList.remove("active");
        const bannerEd = document.getElementById("prog-banner-edicao");
        if (bannerEd) bannerEd.style.display = "none";

        const filtroUn = document.getElementById("prog-filtro-unidade");
        if (filtroUn) filtroUn.value = "";

        limparCamposFormularioProgramacao();
        irParaSubstep3(1);
        irParaStepProgramacao(1, true);
    }

    function validarStepProgramacao(step) {
        limparTodosErrosCampos();

        if (step === 1) {
            const selUnidade = document.getElementById("prog-select-unidade");
            const inpData = document.getElementById("prog-data");
            if (!selUnidade?.value) {
                marcarErroCampo(selUnidade);
                mostrarToast("Selecione a unidade antes de continuar.", true);
                return false;
            }
            if (!inpData?.value) {
                marcarErroCampo(inpData);
                mostrarToast("Selecione a data antes de continuar.", true);
                return false;
            }
            if (!progTurnoAtual || (progTurnoAtual !== "DIURNO" && progTurnoAtual !== "NOTURNO")) {
                marcarErroCampo("prog-turno-group");
                mostrarToast("Escolha um turno (Diurno ou Noturno) antes de prosseguir.", true);
                return false;
            }
            return true;
        }

        if (step === 2) {
            const qtdProg = obterTotalAuxiliaresStep2();
            const inp12 = document.getElementById("prog-aux-12h");
            const inpEnf = document.getElementById("prog-busca-enfermeiro");
            const inpLeitos = document.getElementById("prog-leitos-fisicos");
            const inpBloq = document.getElementById("prog-leitos-bloqueados");

            const leitosFisicos = parseInt(inpLeitos?.value || "0", 10);
            const leitosBloq = parseInt(inpBloq?.value || "0", 10);

            if (progEnfermeirosSelecionados.length === 0) {
                marcarErroCampo(inpEnf);
                mostrarToast("Selecione pelo menos um(a) Enfermeiro(a) pelo crachá.", true);
                return false;
            }
            if (qtdProg < 1) {
                marcarErroCampo(inp12);
                mostrarToast("Informe a quantidade de Aux/Téc. Enfermagem.", true);
                return false;
            }
            if (leitosFisicos < 1) {
                marcarErroCampo(inpLeitos);
                mostrarToast("Informe a quantidade de leitos disponíveis.", true);
                return false;
            }
            if (leitosBloq < 0 || leitosBloq > leitosFisicos) {
                marcarErroCampo(inpBloq);
                mostrarToast("Leitos bloqueados não pode exceder os leitos disponíveis.", true);
                return false;
            }

            const infoNovos = obterDetalheColabNovos();
            if (infoNovos.tem_novos) {
                if (!infoNovos.lista.length) {
                    marcarErroCampo("prog-qtd-colab-novos");
                    mostrarToast("Informe a quantidade de colaboradores novos.", true);
                    return false;
                }
                const incompleto = infoNovos.lista.find(item => item.pacientes < 1);
                if (incompleto) {
                    marcarErroCampo(incompleto.input_id);
                    mostrarToast(`Informe a quantidade de pacientes do Colaborador Novo ${String(incompleto.colaborador).padStart(2, "0")}.`, true);
                    return false;
                }
            }

            return true;
        }

        if (step === 3) {
            const heData = obterDadosHoraExtraStep3();
            if (heData.erro) {
                if (heData.campo_erro) marcarErroCampo(heData.campo_erro);
                mostrarToast(heData.erro, true);
                return false;
            }

            const qtdProg = obterTotalAuxiliaresStep2();
            const emp = progRemanejamentosLista.filter(r => r.tipo === "EMPRESTIMO").reduce((a, b) => a + b.quantidade, 0);
            const rec = progRemanejamentosLista.filter(r => r.tipo === "RECEBIMENTO").reduce((a, b) => a + b.quantidade, 0);
            if ((qtdProg - emp + rec) < 1) {
                mostrarToast("O total do Quadro de Colaboradores não pode ser menor que 1.", true);
                return false;
            }
            return true;
        }

        return true;
    }

    function avancarStepProgramacao(stepOrigem) {
        if (!validarStepProgramacao(stepOrigem)) return;
        irParaStepProgramacao(stepOrigem + 1, true);
    }

    function irParaStepProgramacao(destino, pularValidacao = false) {
        if (!pularValidacao && destino > progStepAtual) {
            for (let s = progStepAtual; s < destino; s++) {
                if (!validarStepProgramacao(s)) return;
            }
        }

        progStepAtual = destino;
        for (let i = 1; i <= 4; i++) {
            const pane = document.getElementById(`prog-step-${i}`);
            if (pane) pane.style.display = (i === destino) ? "block" : "none";
        }

        const meta = PROG_STEPS_META[destino] || PROG_STEPS_META[1];
        _setTextSafe("lbl-prog-step-titulo", meta.titulo);
        _setTextSafe("lbl-prog-step-pct", `${meta.pct}% concluído`);
        const barraFill = document.getElementById("barra-prog-step-fill");
        if (barraFill) barraFill.style.width = `${meta.pct}%`;

        aplicarVisibilidadeTurnoNoturno();
        atualizarVisibilidadePacientesManual();

        if (destino === 3) {
            irParaSubstep3(1);
        } else if (destino === 4) {
            atualizarResumoCabecalhoStep4();
            recalcularIndicadoresProgramacao();
            atualizarPreviewObservacaoResumo();
        }
    }

    function atualizarResumoCabecalhoStep4() {
        const selUnidade = document.getElementById("prog-select-unidade");
        const unidade = (selUnidade && selUnidade.value) ? selUnidade.value : "--";
        const dataIso = document.getElementById("prog-data")?.value || "";
        const dataBr = dataIso ? dataIso.split("-").reverse().join("/") : "--";
        const enfTexto = progEnfermeirosSelecionados.length
            ? progEnfermeirosSelecionados.map(e => `${e.cracha} - ${e.nome}`).join(" | ")
            : "--";

        _setTextSafe("resumo-unidade-nome", unidade);
        _setTextSafe("resumo-data-turno", `${dataBr} • ${progTurnoAtual || "--"}`);
        _setTextSafe("resumo-enfermeiros-nomes", enfTexto);

        aplicarVisibilidadeTurnoNoturno();

        const boxNovos = document.getElementById("resumo-box-novos");
        const cardsNovosEl = document.getElementById("resumo-novos-cards");
        const infoNovos = obterDetalheColabNovos();
        if (boxNovos && cardsNovosEl) {
            if (infoNovos.tem_novos && infoNovos.lista.length) {
                _setTextSafe(
                    "resumo-novos-titulo",
                    `Colaboradores Novos (${infoNovos.lista.length} colab. • ${infoNovos.total_pacientes} pacientes)`
                );
                cardsNovosEl.innerHTML = infoNovos.lista
                    .map(c => `
                        <span style="display:inline-flex; align-items:center; gap:6px; padding:5px 11px; border-radius:999px; background:#ecfdf5; border:1px solid #a7f3d0; font-size:0.78rem; font-weight:700; color:#065f46;">
                            Colaborador Novo ${String(c.colaborador).padStart(2, "0")}: <strong>${c.pacientes} pac.</strong>
                        </span>
                    `)
                    .join("");
                boxNovos.style.display = "block";
            } else {
                boxNovos.style.display = "none";
            }
        }

        const boxExtra = document.getElementById("resumo-box-cobertura-extra");
        const extraEl = document.getElementById("resumo-cobertura-extra-texto");
        if (boxExtra && extraEl) {
            const blocosHtml = [];

            if (progRemanejamentosLista.length) {
                blocosHtml.push(
                    progRemanejamentosLista
                        .map(r => {
                            const tipoLbl = r.tipo === "EMPRESTIMO" ? "Empréstimo (-)" : "Recebimento (+)";
                            const tagInt = r.origem_integrada ? " • [Automático / Integrada]" : "";
                            return `<div><strong>${tipoLbl} (${r.quantidade} colab.):</strong> ${_escaparHtmlProg(r.unidade_contraparte)}${tagInt} ${r.justificativa ? `— <em>${_escaparHtmlProg(r.justificativa)}</em>` : ""}</div>`;
                        })
                        .join("")
                );
            }

            const heInfo = obterDadosHoraExtraStep3();
            if (heInfo.ativo && !heInfo.erro) {
                const itensHeStr = heInfo.itens.map(it => `Solicitação ${it.numero}: ${_escaparHtmlProg(it.justificativa)}`).join(" • ");
                blocosHtml.push(
                    `<div style="margin-top:${blocosHtml.length ? "6px" : "0"};"><strong>Solicitação de Hora Extra (${heInfo.quantidade} func.):</strong> Enviada para <strong>${_escaparHtmlProg(heInfo.autorizador)}</strong> — <em>${itensHeStr}</em></div>`
                );
            }

            if (blocosHtml.length) {
                extraEl.innerHTML = blocosHtml.join("");
                boxExtra.style.display = "block";
            } else {
                boxExtra.style.display = "none";
            }
        }
    }

    function selecionarTurnoProgramacao(turno, recarregarContexto = true) {
        limparErroCampo("prog-turno-group");
        progTurnoAtual = (turno || "").trim().toUpperCase();
        document.getElementById("btn-turno-pendente")?.classList.toggle("active", progTurnoAtual === "");
        document.getElementById("btn-turno-diurno")?.classList.toggle("active", progTurnoAtual === "DIURNO");
        document.getElementById("btn-turno-noturno")?.classList.toggle("active", progTurnoAtual === "NOTURNO");

        aplicarVisibilidadeTurnoNoturno();
        atualizarTotalAuxiliaresStep2();

        if (recarregarContexto && (progTurnoAtual === "DIURNO" || progTurnoAtual === "NOTURNO")) {
            carregarContextoProgramacao();
        } else if (progTurnoAtual === "") {
            const bannerEd = document.getElementById("prog-banner-edicao");
            if (bannerEd) bannerEd.style.display = "none";
        }
    }

    function buscarEnfermeiroProgDebounced() {
        clearTimeout(timerBuscaEnfermeiroProg);
        const termo = (document.getElementById("prog-busca-enfermeiro")?.value || "").trim();
        const box = document.getElementById("prog-resultados-enfermeiro");
        if (!box) return;

        if (termo.length < 2) {
            box.style.display = "none";
            return;
        }

        timerBuscaEnfermeiroProg = setTimeout(async () => {
            try {
                const res = await fetch(`/api/colaboradores/buscar?q=${encodeURIComponent(termo)}`, { cache: "no-store" });
                const d = await res.json();
                const colabs = (d.colaboradores || []).filter(
                    c => !progEnfermeirosSelecionados.some(sel => sel.id === c.id)
                );

                if (!colabs.length) {
                    box.innerHTML = '<div class="prog-autocomplete-item"><span>Nenhum colaborador encontrado.</span></div>';
                } else {
                    box.innerHTML = colabs.map(c => `
                        <div class="prog-autocomplete-item" onclick='selecionarEnfermeiroProg(${JSON.stringify(c)})'>
                            <strong>${_escaparHtmlProg(c.cracha)} — ${_escaparHtmlProg(c.nome)}</strong>
                            <span>${_escaparHtmlProg(c.codigo_cc)} - ${_escaparHtmlProg(c.centro_custo)}</span>
                        </div>
                    `).join("");
                }
                box.style.display = "block";
            } catch (err) {
                box.style.display = "none";
            }
        }, 250);
    }

    function selecionarEnfermeiroProg(colab) {
        if (!colab || progEnfermeirosSelecionados.some(e => e.id === colab.id)) return;
        progEnfermeirosSelecionados.push({
            id: colab.id,
            cracha: colab.cracha,
            nome: colab.nome,
            centro_custo: colab.centro_custo || "",
        });
        document.getElementById("prog-busca-enfermeiro").value = "";
        limparErroCampo("prog-busca-enfermeiro");
        document.getElementById("prog-resultados-enfermeiro").style.display = "none";
        renderizarEnfermeirosSelecionados();
    }

    function removerEnfermeiroProg(id) {
        progEnfermeirosSelecionados = progEnfermeirosSelecionados.filter(e => e.id !== id);
        renderizarEnfermeirosSelecionados();
    }

    function renderizarEnfermeirosSelecionados() {
        const container = document.getElementById("prog-lista-enfermeiros");
        if (!container) return;
        if (!progEnfermeirosSelecionados.length) {
            container.innerHTML = "";
            return;
        }
        container.innerHTML = progEnfermeirosSelecionados.map(e => `
            <div class="prog-enf-chip">
                <div>
                    <strong>${_escaparHtmlProg(e.cracha)} — ${_escaparHtmlProg(e.nome)}</strong>
                    ${e.centro_custo ? `<span>${_escaparHtmlProg(e.centro_custo)}</span>` : ""}
                </div>
                <button type="button" onclick="removerEnfermeiroProg(${Number(e.id)})" title="Remover">×</button>
            </div>
        `).join("");
    }

    document.addEventListener("click", (e) => {
        const wrap = document.querySelector(".prog-autocomplete-wrap");
        const box = document.getElementById("prog-resultados-enfermeiro");
        if (wrap && box && !wrap.contains(e.target)) {
            box.style.display = "none";
        }
    });

    function filtrarSelectUnidadesProg() {
        const sel = document.getElementById("prog-select-unidade");
        const atual = sel.value;
        const termo = _normProg(document.getElementById("prog-filtro-unidade")?.value || "");
        const filtradas = termo
            ? progTodasUnidadesCenso.filter(u => _normProg(u.nome_unidade).includes(termo))
            : progTodasUnidadesCenso;

        sel.innerHTML = filtradas
            .map(u => `<option value="${_escaparHtmlProg(u.nome_unidade)}">${_escaparHtmlProg(u.nome_unidade)}</option>`)
            .join("");

        if (atual && filtradas.some(u => u.nome_unidade === atual)) {
            sel.value = atual;
        } else if (filtradas.length) {
            sel.value = filtradas[0].nome_unidade;
            carregarContextoProgramacao();
        }
    }

    async function carregarContextoProgramacao(forcarLimpeza = false) {
        const selUnidade = document.getElementById("prog-select-unidade");
        const inpData = document.getElementById("prog-data");
        if (!selUnidade || !inpData) return;

        const nomeUnidade = selUnidade.value || "";
        const dataVal = inpData.value || "";

        const unidadeCache = progTodasUnidadesCenso.find(u => u.nome_unidade === nomeUnidade);
        if (unidadeCache) {
            progPacientesInternadosAtual = Number(unidadeCache.qtd_internacao || 0);
            _setTextSafe("lbl-prog-censo-sync", `Censo MV: ${progPacientesInternadosAtual} internados`);
            atualizarVisibilidadePacientesManual();
            recalcularIndicadoresProgramacao();
        }

        if (_abortControllerProgCtx) {
            _abortControllerProgCtx.abort();
        }
        _abortControllerProgCtx = new AbortController();
        const { signal } = _abortControllerProgCtx;

        const params = new URLSearchParams();
        if (nomeUnidade) params.set("nome_unidade", nomeUnidade);
        if (dataVal) params.set("data", dataVal);
        if (progTurnoAtual) params.set("turno", progTurnoAtual);

        try {
            const res = await fetch(`/api/programacao-assistencial/contexto?${params.toString()}`, {
                cache: "no-store",
                signal,
            });
            const d = await res.json();
            if (!d.sucesso) {
                _setTextSafe("lbl-prog-censo-sync", "Censo: indisponível");
                mostrarToast(d.mensagem || "Erro ao carregar unidade.", true);
                return;
            }

            progTodasUnidadesCenso = d.unidades || [];

            if (progTodasUnidadesCenso.length) {
                const valorAntes = selUnidade.value;
                const filtroTexto = _normProg(document.getElementById("prog-filtro-unidade")?.value || "");
                const listaRender = filtroTexto
                    ? progTodasUnidadesCenso.filter(u => _normProg(u.nome_unidade).includes(filtroTexto))
                    : progTodasUnidadesCenso;

                selUnidade.innerHTML = listaRender
                    .map(u => `<option value="${_escaparHtmlProg(u.nome_unidade)}">${_escaparHtmlProg(u.nome_unidade)}</option>`)
                    .join("");

                if (valorAntes && listaRender.some(u => u.nome_unidade === valorAntes)) {
                    selUnidade.value = valorAntes;
                } else if (d.unidade_selecionada && listaRender.some(u => u.nome_unidade === d.unidade_selecionada)) {
                    selUnidade.value = d.unidade_selecionada;
                } else if (listaRender.length) {
                    selUnidade.value = listaRender[0].nome_unidade;
                }
            }

            if (!inpData.value && d.data_padrao) {
                inpData.value = d.data_padrao;
            }

            const censo = d.censo || {};
            progPacientesInternadosAtual = Number(censo.qtd_internacao || 0);
            _setTextSafe(
                "lbl-prog-censo-sync",
                censo.atualizado_em
                    ? `Censo MV: ${progPacientesInternadosAtual} internados (${censo.atualizado_em})`
                    : `Censo MV: ${progPacientesInternadosAtual} internados`
            );
            atualizarVisibilidadePacientesManual();

            const leitosCadastrados = Number(
                d.leitos_fisicos_cadastrados ?? d.leitos_fisicos_sugeridos ?? 0
            );
            const inpLeitosFisicos = document.getElementById("prog-leitos-fisicos");
            const inpPacManual = document.getElementById("prog-pacientes-internados-manual");

            const bannerEdicao = document.getElementById("prog-banner-edicao");
            if (progTurnoAtual && d.programacao_existente) {
                const pe = d.programacao_existente;
                const parsedObs = _parsearBlocosObservacaoSalva(pe.observacao || "");

                progEnfermeirosSelecionados = parsedObs.enfermeirosLista || [];
                renderizarEnfermeirosSelecionados();

                document.getElementById("prog-aux-12h").value = pe.eh_rascunho ? "" : (pe.qtd_aux_12h ?? pe.qtd_colaboradores_programados);
                document.getElementById("prog-aux-6h-manha").value = progTurnoAtual === "NOTURNO" ? 0 : (pe.qtd_aux_6h_manha ?? 0);
                document.getElementById("prog-aux-6h-tarde").value = progTurnoAtual === "NOTURNO" ? 0 : (pe.qtd_aux_6h_tarde ?? 0);
                aplicarVisibilidadeTurnoNoturno();
                atualizarTotalAuxiliaresStep2();

                const radioNovos = document.querySelector(`input[name="prog_tem_novos"][value="${pe.tem_colaboradores_novos ? "1" : "0"}"]`);
                if (radioNovos) radioNovos.checked = true;
                aoMudarTemColabNovos();
                if (pe.tem_colaboradores_novos && pe.detalhe_colaboradores_novos?.length) {
                    document.getElementById("prog-qtd-colab-novos").value = pe.detalhe_colaboradores_novos.length;
                    renderizarCamposColabNovos(pe.detalhe_colaboradores_novos.map(x => x.pacientes));
                }

                if (inpLeitosFisicos) inpLeitosFisicos.value = pe.leitos_fisicos || leitosCadastrados || "";
                document.getElementById("prog-leitos-bloqueados").value = pe.leitos_bloqueados || 0;
                if (inpPacManual && progPacientesInternadosAtual <= 0) {
                    inpPacManual.value = pe.pacientes_internados || 0;
                }
                document.getElementById("prog-observacao").value = parsedObs.obsLivre.join("\n");
                atualizarPreviewObservacaoResumo();

                progRemanejamentosLista = (pe.remanejamentos || []).map((r, rIdx) => ({
                    card_idx: rIdx,
                    colaborador_num: String(rIdx + 1).padStart(2, "0"),
                    tipo: r.tipo,
                    quantidade: r.quantidade,
                    unidade_contraparte: r.unidade_contraparte,
                    justificativa: r.justificativa || "",
                    origem_integrada: Boolean(r.origem_integrada),
                }));

                const temProprios = progRemanejamentosLista.some(r => !r.origem_integrada);
                const radioRem = document.querySelector(`input[name="prog_houve_remanejamento"][value="${temProprios ? "SIM" : "NAO"}"]`);
                if (radioRem) radioRem.checked = true;
                aoMudarHouveRemanejamento();
                renderizarBannerMovimentacoesIntegradas();

                const solHe = pe.solicitacao_hora_extra;
                if (solHe && solHe.qtd_horas_extras > 0) {
                    const radioSimHE = document.querySelector('input[name="prog_houve_he"][value="SIM"]');
                    if (radioSimHE) radioSimHE.checked = true;
                    const inpQtdHE = document.getElementById("prog-qtd-horas-extras");
                    if (inpQtdHE) inpQtdHE.value = solHe.qtd_horas_extras;
                    await garantirAprovadoresHoraExtraCarregados(solHe.aprovador_usuario_id || "");
                    const boxHE = document.getElementById("prog-box-hora-extra");
                    if (boxHE) boxHE.style.display = "block";
                    renderizarCardsHorasExtras(solHe.justificativas || []);
                } else {
                    const radioNaoHE = document.querySelector('input[name="prog_houve_he"][value="NAO"]');
                    if (radioNaoHE) radioNaoHE.checked = true;
                    await aoMudarHouveHoraExtra();
                }

                if (bannerEdicao) {
                    bannerEdicao.style.display = "block";
                    if (pe.eh_rascunho) {
                        const totalDeb = progRemanejamentosLista
                            .filter(x => x.tipo === "EMPRESTIMO")
                            .reduce((a, b) => a + b.quantidade, 0);
                        const infoDeb = totalDeb > 0 ? ` • Débito automático de -${totalDeb} colab. já aplicado` : "";
                        _setTextSafe(
                            "lbl-prog-banner-edicao",
                            `Rascunho pré-preenchido via movimentação/remanejamento (${progRemanejamentosLista.length} registro(s)${infoDeb}). Complete sua equipe e salve.`
                        );
                    } else {
                        _setTextSafe(
                            "lbl-prog-banner-edicao",
                            `Relatório ${progTurnoAtual} já salvo (${pe.atualizado_em}). Salvar irá atualizar e sobrescrever este turno.`
                        );
                    }
                }
            } else {
                if (forcarLimpeza || progTurnoAtual) {
                    limparCamposFormularioProgramacao();
                }
                if (inpLeitosFisicos && leitosCadastrados > 0) {
                    inpLeitosFisicos.value = leitosCadastrados;
                    limparErroCampo(inpLeitosFisicos);
                }
                if (bannerEdicao) bannerEdicao.style.display = "none";
            }

            aplicarVisibilidadeTurnoNoturno();
            atualizarVisibilidadePacientesManual();
            renderizarListaRemanejamentos();
            recalcularIndicadoresProgramacao();
            if (progStepAtual === 4) atualizarResumoCabecalhoStep4();
        } catch (err) {
            if (err.name === "AbortError") return;
            mostrarToast("Falha ao carregar Programação Assistencial.", true);
        }
    }

    function removerRemanejamentoLista(idx) {
        const item = progRemanejamentosLista[idx];
        if (!item) return;
        if (item.origem_integrada) {
            mostrarToast("Este remanejamento foi lançado pela unidade contraparte ou pela coordenação e é descontado automaticamente.", true);
            return;
        }
        progRemanejamentosLista.splice(idx, 1);
        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();
    }

    function renderizarListaRemanejamentos() {
        const wrap = document.getElementById("prog-lista-remanejamentos-wrap");
        const listEl = document.getElementById("prog-lista-remanejamentos");
        if (!wrap || !listEl) return;

        if (!progRemanejamentosLista.length) {
            wrap.style.display = "none";
            listEl.innerHTML = "";
            return;
        }

        wrap.style.display = "block";
        listEl.innerHTML = progRemanejamentosLista.map((r, idx) => {
            const isEmp = r.tipo === "EMPRESTIMO";
            const badgeOrigem = r.origem_integrada
                ? `<span style="display:inline-block; margin-left:6px; padding:2px 7px; border-radius:999px; background:#dbeafe; color:#1e40af; font-size:0.68rem; font-weight:800;">Automático</span>`
                : "";
            const btnDelHtml = r.origem_integrada
                ? `<span style="font-size:0.7rem; font-weight:700; color:#64748b; padding:0 6px;">Vinculado</span>`
                : `<button type="button" class="prog-btn-del" onclick="removerRemanejamentoLista(${idx})" title="Remover movimentação" aria-label="Remover movimentação">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1">
                            <polyline points="3 6 5 6 21 6"></polyline>
                            <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"></path>
                        </svg>
                   </button>`;

            return `
                <div class="prog-rem-row ${isEmp ? "row-out" : "row-in"}">
                    <div class="prog-rem-row-left">
                        <span class="prog-rem-tag ${isEmp ? "tag-out" : "tag-in"}">
                            ${isEmp ? `EMPRÉSTIMO (-${r.quantidade})` : `RECEBIMENTO (+${r.quantidade})`}
                        </span>
                        <div class="prog-rem-dest">
                            <strong>${isEmp ? "Destino" : "Origem"}:</strong> ${_escaparHtmlProg(r.unidade_contraparte)} ${badgeOrigem}
                            ${r.justificativa ? `<span style="display:block; font-size:0.75rem; color:#64748b;">Motivo: ${_escaparHtmlProg(r.justificativa)}</span>` : ""}
                        </div>
                    </div>
                    ${btnDelHtml}
                </div>
            `;
        }).join("");
    }

    function recalcularIndicadoresProgramacao() {
        const isNoturno = progTurnoAtual === "NOTURNO";
        const qtd12h = Math.max(0, parseInt(document.getElementById("prog-aux-12h")?.value || "0", 10));
        const qtd6m = isNoturno ? 0 : Math.max(0, parseInt(document.getElementById("prog-aux-6h-manha")?.value || "0", 10));
        const qtd6t = isNoturno ? 0 : Math.max(0, parseInt(document.getElementById("prog-aux-6h-tarde")?.value || "0", 10));
        const qtdProg = qtd12h + qtd6m + qtd6t;

        const leitosFisicos = Math.max(0, parseInt(document.getElementById("prog-leitos-fisicos")?.value || "0", 10));
        const leitosBloq = Math.max(0, parseInt(document.getElementById("prog-leitos-bloqueados")?.value || "0", 10));
        const pacientesEfetivos = obterPacientesInternadosEfetivo();

        const emprestados = progRemanejamentosLista
            .filter(r => r.tipo === "EMPRESTIMO")
            .reduce((acc, r) => acc + r.quantidade, 0);
        const recebidos = progRemanejamentosLista
            .filter(r => r.tipo === "RECEBIMENTO")
            .reduce((acc, r) => acc + r.quantidade, 0);

        const houveHE = document.querySelector('input[name="prog_houve_he"]:checked')?.value === "SIM";
        const qtdHE = houveHE
            ? Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-horas-extras")?.value || "1", 10)))
            : 0;

        const efetivos = Math.max(0, qtdProg - emprestados + recebidos);
        const leitosOperacionais = Math.max(0, leitosFisicos - leitosBloq);
        const leitosVagos = Math.max(0, leitosOperacionais - pacientesEfetivos);

        const taxaOcupacao = leitosOperacionais > 0
            ? (pacientesEfetivos / leitosOperacionais) * 100
            : 0;
        const pacPorColab = efetivos > 0 ? (pacientesEfetivos / efetivos) : 0;
        const leitosPorColab = efetivos > 0 ? (leitosOperacionais / efetivos) : 0;

        _setTextSafe("stat-prog-base", qtdProg);
        _setTextSafe("stat-prog-12h-val", `${qtd12h} ${qtd12h === 1 ? "colab." : "colabs."}`);
        _setTextSafe("stat-prog-6hm-val", `${qtd6m} ${qtd6m === 1 ? "colab." : "colabs."}`);
        _setTextSafe("stat-prog-6ht-val", `${qtd6t} ${qtd6t === 1 ? "colab." : "colabs."}`);

        _setTextSafe("stat-prog-emp", `-${emprestados}`);
        _setTextSafe("stat-prog-rec", `+${recebidos}`);
        _setTextSafe("stat-prog-efetivos", efetivos);
        _setTextSafe("stat-prog-he", qtdHE > 0 ? `${qtdHE} ped.` : "0");

        _setTextSafe("ind-leitos-fisicos", leitosFisicos);
        _setTextSafe("ind-pacientes-internados", pacientesEfetivos);
        _setTextSafe("ind-leitos-vagos", leitosVagos);
        _setTextSafe("ind-taxa-ocupacao", `${formatarDecimalBR(taxaOcupacao)}%`);
        _setTextSafe("ind-pac-por-colab", formatarDecimalBR(pacPorColab));
        _setTextSafe("ind-leitos-por-colab", formatarDecimalBR(leitosPorColab));

        _setTextSafe(
            "lbl-ocupacao-detalhe",
            `${pacientesEfetivos} pacientes / ${leitosOperacionais} leitos`
            + (leitosBloq > 0 ? ` (${leitosBloq} bloq.)` : "")
        );

        const pctBarra = Math.min(100, Math.max(0, taxaOcupacao));
        const barra = document.getElementById("barra-ocupacao-fill");
        if (barra) {
            barra.style.width = `${pctBarra}%`;
            barra.style.background = taxaOcupacao > 100 ? "#dc2626" : "#10b981";
        }
    }

    async function salvarProgramacaoAssistencial() {
        if (!temPermissaoUI("prog_gerar_relatorio")) return;
        const nomeUnidade = document.getElementById("prog-select-unidade")?.value || "";
        const dataProg = document.getElementById("prog-data")?.value || "";
        const turnoSalvar = (progTurnoAtual || "").trim().toUpperCase();
        const isNoturno = turnoSalvar === "NOTURNO";
        const qtd12h = Math.max(0, parseInt(document.getElementById("prog-aux-12h")?.value || "0", 10));
        const qtd6m = isNoturno ? 0 : Math.max(0, parseInt(document.getElementById("prog-aux-6h-manha")?.value || "0", 10));
        const qtd6t = isNoturno ? 0 : Math.max(0, parseInt(document.getElementById("prog-aux-6h-tarde")?.value || "0", 10));
        const qtdProg = qtd12h + qtd6m + qtd6t;
        const leitosFisicos = parseInt(document.getElementById("prog-leitos-fisicos")?.value || "0", 10);
        const leitosBloq = parseInt(document.getElementById("prog-leitos-bloqueados")?.value || "0", 10);
        const pacientesManual = Math.max(0, parseInt(document.getElementById("prog-pacientes-internados-manual")?.value || "0", 10));
        const obsLivre = (document.getElementById("prog-observacao")?.value || "").trim();

        if (!nomeUnidade || !dataProg || (turnoSalvar !== "DIURNO" && turnoSalvar !== "NOTURNO") || qtdProg < 1 || leitosFisicos < 1) {
            mostrarToast("Preencha unidade, data, turno, Aux/Téc. Enfermagem e leitos.", true);
            return;
        }

        const heInfo = obterDadosHoraExtraStep3();
        if (heInfo.erro) {
            mostrarToast(heInfo.erro, true);
            return;
        }

        const enfResumo = progEnfermeirosSelecionados.length
            ? `Enfermeiro(a): ${progEnfermeirosSelecionados.map(e => `${e.cracha} - ${e.nome}`).join(", ")}`
            : "";
        const heResumo = heInfo.ativo
            ? `Solicitação Hora Extra (${heInfo.quantidade}) para ${heInfo.autorizador}: ${heInfo.itens.map(x => `Solicitação ${x.numero} - ${x.justificativa}`).join("; ")}`
            : "";
        const remResumo = progRemanejamentosLista.length
            ? `Movimentações: ${progRemanejamentosLista.map(r => `${r.tipo === "EMPRESTIMO" ? "Empréstimo" : "Recebimento"} (${r.quantidade} colab. • ${r.unidade_contraparte}) ${r.justificativa ? `- ${r.justificativa}` : ""}`).join("; ")}`
            : "";
        const obsAdicional = obsLivre ? `Obs: ${obsLivre}` : "";

        const observacaoFinal = [enfResumo, heResumo, remResumo, obsAdicional].filter(Boolean).join(" | ");
        const infoNovos = obterDetalheColabNovos();

        const payloadHE = heInfo.ativo
            ? {
                ativo: true,
                aprovador_usuario_id: heInfo.aprovador_usuario_id,
                autorizador: heInfo.autorizador,
                quantidade: heInfo.quantidade,
                itens: heInfo.itens,
                justificativa: heInfo.itens.map(x => `Solicitação ${x.numero}: ${x.justificativa}`).join(" | "),
            }
            : { ativo: false };

        const btn = document.getElementById("btn-salvar-programacao");
        if (btn) {
            btn.disabled = true;
            btn.classList.add("is-loading");
            btn.innerText = "Salvando...";
        }

        try {
            const res = await fetch("/api/programacao-assistencial", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    nome_unidade: nomeUnidade,
                    data_programacao: dataProg,
                    turno: turnoSalvar,
                    qtd_colaboradores_programados: qtdProg,
                    qtd_aux_12h: qtd12h,
                    qtd_aux_6h_manha: qtd6m,
                    qtd_aux_6h_tarde: qtd6t,
                    tem_colaboradores_novos: infoNovos.tem_novos,
                    detalhe_colaboradores_novos: infoNovos.lista,
                    leitos_fisicos: leitosFisicos,
                    leitos_bloqueados: leitosBloq,
                    pacientes_internados_manual: pacientesManual,
                    remanejamentos: progRemanejamentosLista,
                    hora_extra: payloadHE,
                    enfermeiros: progEnfermeirosSelecionados,
                    observacao: observacaoFinal,
                }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                limparCamposFormularioProgramacao();
                const filtroTurno = document.getElementById("filtro-bento-turno");
                if (filtroTurno) filtroTurno.value = "TODOS";
                if (temPermissaoUI("prog_consultar_relatorios")) {
                    await alternarVisaoProgramacao("CONSULTAR");
                } else {
                    resetarWizardProgramacao();
                }
            }
        } catch (err) {
            mostrarToast("Erro ao salvar relatório.", true);
        } finally {
            if (btn) {
                btn.disabled = false;
                btn.classList.remove("is-loading");
                btn.innerText = "Salvar Relatório";
            }
        }
    }

    function togglePastaDataProg(dataChave) {
        if (pastasAbertasProg.has(dataChave)) {
            pastasAbertasProg.delete(dataChave);
        } else {
            pastasAbertasProg.add(dataChave);
        }
        filtrarBentoRelatoriosProg();
    }

    async function carregarBentoRelatoriosProg(silencioso = false, notificarNovas = false) {
        const grid = document.getElementById("grid-bento-relatorios-prog");

        if (!silencioso && grid) {
            grid.innerHTML = `<div class="pasta-cards-grid">${typeof window.gerarSkeletonCardsHtml === "function" ? window.gerarSkeletonCardsHtml(6) : '<div style="text-align:center; color:#64748b; padding:28px;">Carregando relatórios...</div>'}</div>`;
        }

        try {
            const res = await fetch("/api/programacao-assistencial/historico", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                if (!silencioso && grid) {
                    grid.innerHTML = `<div style="text-align:center; color:#dc2626; padding:24px;">${_escaparHtmlProg(d.mensagem)}</div>`;
                }
                return;
            }
            const novosRelatorios = d.relatorios || [];
            _atualizarNotificacoesRespostasHE(novosRelatorios, notificarNovas);

            const novoHash = JSON.stringify(novosRelatorios);
            if (silencioso && novoHash === _ultimoHashBentoProg) {
                return;
            }
            _ultimoHashBentoProg = novoHash;
            progRelatoriosAnterioresCache = novosRelatorios;
            if (grid) {
                filtrarBentoRelatoriosProg();
            }
        } catch (err) {
            if (!silencioso && grid) {
                grid.innerHTML = '<div style="text-align:center; color:#dc2626; padding:24px;">Erro ao carregar relatórios.</div>';
            }
        }
    }

    function filtrarBentoRelatoriosProg() {
        const termo = _normProg(document.getElementById("filtro-bento-relatorios")?.value || "");
        const turnoFiltro = (document.getElementById("filtro-bento-turno")?.value || "TODOS").toUpperCase();
        const heFiltro = (document.getElementById("filtro-bento-he-status")?.value || "TODOS").toUpperCase();

        const lista = progRelatoriosAnterioresCache.filter(r => {
            const turnoItem = (r.turno || "").trim().toUpperCase();
            if (turnoFiltro !== "TODOS" && turnoItem !== turnoFiltro) return false;

            if (heFiltro !== "TODOS") {
                const sol = r.solicitacao_hora_extra;
                if (!sol) return false;
                const itens = Array.isArray(sol.justificativas) && sol.justificativas.length
                    ? sol.justificativas
                    : [{ status: sol.status }];
                const statuses = itens.map(i => String(i.status || sol.status || "PENDENTE").toUpperCase());

                if (heFiltro === "RESPONDIDAS" && !statuses.some(s => s === "APROVADA" || s === "RECUSADA")) return false;
                if (heFiltro === "PENDENTE" && !statuses.includes("PENDENTE")) return false;
                if (heFiltro === "APROVADA" && !statuses.includes("APROVADA")) return false;
                if (heFiltro === "RECUSADA" && !statuses.includes("RECUSADA")) return false;
            }

            if (!termo) return true;
            return (
                _normProg(r.data_br).includes(termo) ||
                _normProg(r.nome_unidade).includes(termo) ||
                _normProg(turnoItem).includes(termo)
            );
        });

        renderizarBentoRelatoriosProg(lista, Boolean(termo || turnoFiltro !== "TODOS" || heFiltro !== "TODOS"));
    }

    function _renderizarSeloStatusSolHE(solHe) {
        if (!solHe) return "";
        const itens = Array.isArray(solHe.justificativas) ? solHe.justificativas : [];
        if (!itens.length) {
            const st = (solHe.status || "PENDENTE").toUpperCase();
            if (st === "APROVADA") {
                return `<span class="status-pill pill-analisada" style="justify-content:space-between; width:100%; gap:6px;"><span>Solicitação 01</span><strong>Aprovada</strong></span>`;
            }
            if (st === "RECUSADA") {
                const condCurta = _formatarCondutaRecusaCurta(solHe);
                return `<span class="status-pill pill-expirado" style="justify-content:space-between; width:100%; gap:6px;"><span>Sol. 01 • Recusada</span><strong>${_escaparHtmlProg(condCurta || "Recusada")}</strong></span>`;
            }
            return `<span class="status-pill pill-pendente" style="justify-content:space-between; width:100%; gap:6px;"><span>Solicitação 01</span><strong>Em Análise</strong></span>`;
        }

        return `
            <div style="display:flex; flex-direction:column; gap:5px; width:100%;">
                ${itens.map((it, idx) => {
                    const num = String(it.numero || String(idx + 1).padStart(2, "0")).padStart(2, "0");
                    const stItem = (it.status || "PENDENTE").toUpperCase();
                    if (stItem === "APROVADA") {
                        return `<span class="status-pill pill-analisada" style="justify-content:space-between; width:100%; gap:6px;"><span>Solicitação ${_escaparHtmlProg(num)}</span><strong>Aprovada</strong></span>`;
                    }
                    if (stItem === "RECUSADA") {
                        const condCurta = _formatarCondutaRecusaCurta(it);
                        return `<span class="status-pill pill-expirado" style="justify-content:space-between; width:100%; gap:6px; text-align:right;"><span>Sol. ${_escaparHtmlProg(num)} • Recusada</span><strong>${_escaparHtmlProg(condCurta || "Recusada")}</strong></span>`;
                    }
                    return `<span class="status-pill pill-pendente" style="justify-content:space-between; width:100%; gap:6px;"><span>Solicitação ${_escaparHtmlProg(num)}</span><strong>Em Análise</strong></span>`;
                }).join("")}
            </div>
        `;
    }

    function renderizarBentoRelatoriosProg(lista, temFiltroAtivo = false) {
        const grid = document.getElementById("grid-bento-relatorios-prog");
        if (!lista.length) {
            grid.innerHTML = '<div style="text-align:center; color:#64748b; padding:28px;">Nenhum relatório registrado até o momento.</div>';
            return;
        }

        const gruposPorData = new Map();
        lista.forEach((r) => {
            const chave = r.data_iso || r.data_br;
            if (!gruposPorData.has(chave)) {
                gruposPorData.set(chave, {
                    data_chave: chave,
                    data_br: r.data_br,
                    itens: []
                });
            }
            gruposPorData.get(chave).itens.push(r);
        });

        const listaPastas = Array.from(gruposPorData.values());

        if (primeiraCargaPastasProg && listaPastas.length > 0) {
            pastasAbertasProg.add(listaPastas[0].data_chave);
            primeiraCargaPastasProg = false;
        }

        grid.innerHTML = `
            <div class="pastas-datas-stack">
                ${listaPastas.map((pasta) => {
                    const aberta = temFiltroAtivo || pastasAbertasProg.has(pasta.data_chave);
                    const qtd = pasta.itens.length;
                    const qtdDiurno = pasta.itens.filter(i => (i.turno || "").trim().toUpperCase() === "DIURNO").length;
                    const qtdNoturno = pasta.itens.filter(i => (i.turno || "").trim().toUpperCase() === "NOTURNO").length;

                    const resumoTurnos = [
                        qtdDiurno ? `${qtdDiurno} Diurno` : "",
                        qtdNoturno ? `${qtdNoturno} Noturno` : ""
                    ].filter(Boolean).join(" • ");

                    const cardsHtml = pasta.itens.map((r) => {
                        const idxReal = progRelatoriosAnterioresCache.indexOf(r);
                        const turnoNorm = (r.turno || "DIURNO").trim().toUpperCase();
                        const isNoturno = turnoNorm === "NOTURNO";
                        const seloHeHtml = _renderizarSeloStatusSolHE(r.solicitacao_hora_extra);

                        const remPendentesAuto = (r.remanejamentos || []).filter(rem => rem.origem_integrada);
                        const seloRemAutoHtml = remPendentesAuto.length
                            ? remPendentesAuto.map(rem => {
                                const isEmp = rem.tipo === "EMPRESTIMO";
                                return `<div style="padding:5px 9px; border-radius:8px; background:${isEmp ? "#fff1f2" : "#eff6ff"}; border:1px solid ${isEmp ? "#fecdd3" : "#bfdbfe"}; color:${isEmp ? "#9f1239" : "#1e40af"}; font-size:0.72rem; font-weight:700;">
                                    ${isEmp ? `Débito (-${rem.quantidade} colab.) p/ ${_escaparHtmlProg(rem.unidade_contraparte)}` : `Crédito (+${rem.quantidade} colab.) de ${_escaparHtmlProg(rem.unidade_contraparte)}`}
                                </div>`;
                            }).join("")
                            : "";

                        return `
                            <div class="prog-bento-card" tabindex="0" role="button" onclick="abrirModalDetalheRelatorioProg(${idxReal})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();abrirModalDetalheRelatorioProg(${idxReal});}">
                                <div class="prog-bento-top">
                                    <span class="prog-bento-date">${_escaparHtmlProg(r.data_br)}</span>
                                    <span class="prog-bento-turno ${isNoturno ? "turno-noturno" : "turno-diurno"}">${_escaparHtmlProg(turnoNorm)}</span>
                                </div>

                                <div class="prog-bento-unidade">${_escaparHtmlProg(r.nome_unidade)}</div>

                                ${seloHeHtml ? `<div>${seloHeHtml}</div>` : ""}
                                ${seloRemAutoHtml ? `<div style="display:flex; flex-direction:column; gap:4px;">${seloRemAutoHtml}</div>` : ""}

                                <div class="prog-bento-metrics">
                                    <div>
                                        <small>Quadro Colaboradores</small>
                                        <strong>${Number(r.qtd_efetivos)} colab.</strong>
                                    </div>
                                    <div>
                                        <small>Ocupação</small>
                                        <strong>${formatarDecimalBR(r.taxa_ocupacao)}%</strong>
                                    </div>
                                </div>

                                <div class="prog-bento-footer">
                                    <span>Clique para abrir o relatório</span>
                                    <span>→</span>
                                </div>
                            </div>
                        `;
                    }).join("");

                    return `
                        <div class="pasta-data-wrapper ${aberta ? "is-open" : ""}">
                            <div class="pasta-data-tab">
                                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                                    <rect x="3" y="4" width="18" height="18" rx="2"></rect>
                                    <line x1="16" y1="2" x2="16" y2="6"></line>
                                    <line x1="8" y1="2" x2="8" y2="6"></line>
                                    <line x1="3" y1="10" x2="21" y2="10"></line>
                                </svg>
                                <span>${_escaparHtmlProg(pasta.data_br)}</span>
                            </div>

                            <div class="pasta-data-body">
                                <button type="button" class="pasta-data-header" aria-expanded="${aberta ? "true" : "false"}" onclick="togglePastaDataProg('${_escaparHtmlProg(pasta.data_chave)}')">
                                    <div class="pasta-header-left">
                                        <div class="pasta-folder-icon">
                                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                                <path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path>
                                            </svg>
                                        </div>
                                        <div>
                                            <div class="pasta-data-titulo">Relatórios de ${_escaparHtmlProg(pasta.data_br)}</div>
                                            <div class="pasta-data-sub">${_escaparHtmlProg(resumoTurnos || "Programação Assistencial")}</div>
                                        </div>
                                    </div>

                                    <div class="pasta-header-right">
                                        <span class="pasta-qtd-pill">${qtd} ${qtd === 1 ? "relatório" : "relatórios"}</span>
                                        <svg class="pasta-chevron" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4">
                                            <polyline points="6 9 12 15 18 9"></polyline>
                                        </svg>
                                    </div>
                                </button>

                                ${aberta ? `
                                    <div class="pasta-data-content">
                                        <div class="pasta-cards-grid">
                                            ${cardsHtml}
                                        </div>
                                    </div>
                                ` : ""}
                            </div>
                        </div>
                    `;
                }).join("")}
            </div>
        `;
    }

    function abrirModalDetalheRelatorioProg(idx) {
        const r = progRelatoriosAnterioresCache[idx];
        if (!r) return;

        if (r.solicitacao_hora_extra) {
            const vistas = _obterChavesRespostasVistas();
            const sol = r.solicitacao_hora_extra;
            const itens = Array.isArray(sol.justificativas) && sol.justificativas.length
                ? sol.justificativas
                : [{ numero: "01", status: sol.status }];
            itens.forEach((it, i) => {
                const st = String(it.status || sol.status || "PENDENTE").toUpperCase();
                const num = String(it.numero || String(i + 1).padStart(2, "0")).padStart(2, "0");
                if (st === "APROVADA" || st === "RECUSADA") {
                    vistas.add(`${sol.id}:${num}:${st}`);
                }
            });
            _salvarChavesRespostasVistas(vistas);
            _atualizarNotificacoesRespostasHE(progRelatoriosAnterioresCache, false);
        }

        const turnoNorm = (r.turno || "DIURNO").trim().toUpperCase();
        const isNoturno = turnoNorm === "NOTURNO";
        _setTextSafe("det-rel-titulo", `${r.nome_unidade} • ${r.data_br} (${turnoNorm})`);
        _setTextSafe("det-rel-subtitulo", `Registrado por ${r.gestor_nome} • Atualizado em ${r.atualizado_em}`);

        const parsedObs = _parsearBlocosObservacaoSalva(r.observacao);
        const solHe = r.solicitacao_hora_extra;

        let qtdHoraExtraSalva = solHe ? solHe.qtd_horas_extras : 0;
        if (!qtdHoraExtraSalva) {
            const mHe = (parsedObs.horaExtra || "").match(/Hora Extra\s*\((\d+)\)/i);
            if (mHe) qtdHoraExtraSalva = parseInt(mHe[1], 10);
        }

        const remHtml = (r.remanejamentos && r.remanejamentos.length)
            ? r.remanejamentos.map((rem) => {
                const isEmp = rem.tipo === "EMPRESTIMO";
                const tagInt = rem.origem_integrada
                    ? `<span style="margin-left:6px; padding:2px 7px; border-radius:999px; background:#dbeafe; color:#1e40af; font-size:0.68rem; font-weight:800;">Automático</span>`
                    : "";
                return `
                    <div class="prog-rem-row ${isEmp ? "row-out" : "row-in"}">
                        <div class="prog-rem-row-left">
                            <span class="prog-rem-tag ${isEmp ? "tag-out" : "tag-in"}">
                                ${isEmp ? `EMPRÉSTIMO (-${rem.quantidade})` : `RECEBIMENTO (+${rem.quantidade})`}
                            </span>
                            <div class="prog-rem-dest">
                                <strong>${isEmp ? "Destino" : "Origem"}:</strong> ${_escaparHtmlProg(rem.unidade_contraparte)} ${tagInt}
                                ${rem.justificativa ? `<span style="display:block; font-size:0.75rem; color:#64748b;">Motivo: ${_escaparHtmlProg(rem.justificativa)}</span>` : ""}
                            </div>
                        </div>
                    </div>
                `;
            }).join("")
            : '<div style="font-size:0.83rem; color:#64748b;">Sem readequação registrada neste turno.</div>';

        const novosHtml = (r.tem_colaboradores_novos && r.detalhe_colaboradores_novos?.length)
            ? `<div style="margin-top: 12px; padding: 12px 14px; border-radius: 12px; background: #ffffff; border: 1px solid #a7f3d0;">
                   <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; color:#047857; margin-bottom:8px;">
                       Colaboradores Novos (${r.qtd_colaboradores_novos} colab. • ${r.pacientes_colaboradores_novos} pacientes)
                   </div>
                   <div style="display:flex; flex-wrap:wrap; gap:8px;">
                       ${r.detalhe_colaboradores_novos.map(c => `
                           <span style="display:inline-flex; align-items:center; gap:6px; padding:5px 11px; border-radius:999px; background:#ecfdf5; border:1px solid #a7f3d0; font-size:0.78rem; font-weight:700; color:#065f46;">
                               Colaborador Novo ${String(c.colaborador).padStart(2, "0")}: <strong>${c.pacientes} pac.</strong>
                           </span>
                       `).join("")}
                   </div>
               </div>`
            : "";

        let blocoSolicitacaoHeHtml = "";
        if (solHe) {
            const itensHe = Array.isArray(solHe.justificativas) ? solHe.justificativas : [];
            const qtdPend = itensHe.filter(i => (i.status || "PENDENTE") === "PENDENTE").length;
            const qtdAprov = itensHe.filter(i => i.status === "APROVADA").length;
            const qtdRec = itensHe.filter(i => i.status === "RECUSADA").length;

            const st = (solHe.status || "PENDENTE").toUpperCase();
            const isParcial = itensHe.length > 0 && qtdPend === 0 && qtdAprov > 0 && qtdRec > 0;
            const corBg = isParcial ? "#eff6ff" : (st === "APROVADA" ? "#f0fdf4" : (st === "RECUSADA" ? "#fef2f2" : "#fffbeb"));
            const corBorda = isParcial ? "#93c5fd" : (st === "APROVADA" ? "#86efac" : (st === "RECUSADA" ? "#fca5a5" : "#fcd34d"));
            const corTitulo = isParcial ? "#1e40af" : (st === "APROVADA" ? "#15803d" : (st === "RECUSADA" ? "#b91c1c" : "#b45309"));
            const statusLbl = isParcial
                ? `${qtdAprov} APROVADA • ${qtdRec} RECUSADA`
                : (st === "APROVADA" ? "APROVADA" : (st === "RECUSADA" ? "RECUSADA" : "EM ANÁLISE"));

            const itensDetalhadosHtml = itensHe.map((j, idxJ) => {
                const numItem = String(j.numero || String(idxJ + 1).padStart(2, "0")).padStart(2, "0");
                const stJ = (j.status || "PENDENTE").toUpperCase();
                const badgeJ = stJ === "APROVADA"
                    ? '<span class="status-pill pill-analisada">Aprovada</span>'
                    : (stJ === "RECUSADA"
                        ? '<span class="status-pill pill-expirado">Recusada</span>'
                        : '<span class="status-pill pill-pendente">Em Análise</span>');

                const condutaDetalhe = stJ === "RECUSADA" ? _formatarCondutaRecusaDetalhada(j) : "";
                const condutaBoxHtml = condutaDetalhe
                    ? `<div style="margin-top:5px; padding:6px 10px; border-radius:8px; background:#fee2e2; border:1px solid #fca5a5; color:#991b1b; font-size:0.76rem; font-weight:800;">
                           ${_escaparHtmlProg(condutaDetalhe)}
                       </div>`
                    : "";

                return `
                    <div style="background:#ffffff; border:1px solid ${stJ === "RECUSADA" ? "#fca5a5" : "#cbd5e1"}; border-radius:10px; padding:9px 12px; margin-top:6px; display:flex; align-items:flex-start; justify-content:space-between; flex-wrap:wrap; gap:8px; font-size:0.8rem;">
                        <div style="flex:1; min-width:210px;">
                            <strong>Solicitação ${_escaparHtmlProg(numItem)} • ${_escaparHtmlProg(j.justificativa)}</strong>
                            ${condutaBoxHtml}
                            ${j.motivo_resposta ? `<div style="font-size:0.73rem; color:#475569; margin-top:4px;">Parecer completo: <em>${_escaparHtmlProg(j.motivo_resposta)}</em></div>` : ""}
                        </div>
                        ${badgeJ}
                    </div>
                `;
            }).join("");

            blocoSolicitacaoHeHtml = `
                <div style="background:${corBg}; border:1.5px solid ${corBorda}; border-radius:14px; padding:14px 16px;">
                    <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
                        <span style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:${corTitulo};">
                            Solicitação de Hora Extra (${solHe.qtd_horas_extras} func.)
                        </span>
                        <span style="font-size:0.72rem; font-weight:900; color:${corTitulo};">${statusLbl}</span>
                    </div>
                    <div style="font-size:0.83rem; color:#1e293b; line-height:1.45;">
                        <strong>Aprovador destinatário:</strong> ${_escaparHtmlProg(solHe.aprovador_nome)}
                    </div>
                    ${itensDetalhadosHtml}
                    ${solHe.respondido_por ? `<div style="font-size:0.75rem; color:#475569; margin-top:6px;">Última resposta por <strong>${_escaparHtmlProg(solHe.respondido_por)}</strong> em ${_escaparHtmlProg(solHe.respondido_em)}</div>` : ""}
                </div>
            `;
        } else if (parsedObs.horaExtra || parsedObs.movimentacoes) {
            blocoSolicitacaoHeHtml = `
                <div style="background:#eff6ff; border:1px solid #bfdbfe; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1e40af; margin-bottom:8px;">
                        Solicitações e Justificativas Registradas
                    </div>
                    ${parsedObs.horaExtra ? `<div style="font-size:0.84rem; color:#1e3a8a; margin-bottom:${parsedObs.movimentacoes ? "8px" : "0"}; line-height:1.45;"><strong>${_escaparHtmlProg(parsedObs.horaExtra)}</strong></div>` : ""}
                    ${parsedObs.movimentacoes ? `<div style="font-size:0.82rem; color:#1e40af; line-height:1.45;"><strong>Detalhe das Movimentações:</strong> ${_escaparHtmlProg(parsedObs.movimentacoes)}</div>` : ""}
                </div>
            `;
        }

        const textoObsLivre = parsedObs.obsLivre.length
            ? _escaparHtmlProg(parsedObs.obsLivre.join(" • "))
            : "Nenhuma observação adicional registrada pelo gestor.";

        const condutaGestorHtml = r.conduta_assistencial
            ? `<div style="padding: 13px 16px; border-radius: 14px; background: #eff6ff; border: 1.5px solid #93c5fd; font-size: 0.84rem; color: #1e3a8a; line-height: 1.5;">
                   <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1d4ed8; margin-bottom:4px;">
                       Conduta Aplicada
                   </div>
                   <div><strong>Ocorrência:</strong> ${_escaparHtmlProg((r.conduta_assistencial.ocorrencias_lista || []).join(" + "))}</div>
                   <div><strong>Conduta:</strong> ${_escaparHtmlProg(r.conduta_assistencial.resumo_completo)}</div>
                   <div style="font-size:0.74rem; color:#475569; margin-top:4px;">Registrado por ${_escaparHtmlProg(r.conduta_assistencial.registrado_por)} em ${_escaparHtmlProg(r.conduta_assistencial.atualizado_em)}</div>
               </div>`
            : "";

        const badgesEscalaHtml = isNoturno
            ? `<span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">Plantão 12h: <strong>${r.qtd_aux_12h || 0}</strong></span>`
            : `<span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">Plantão 12h: <strong>${r.qtd_aux_12h || 0}</strong></span>
               <span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">6h Manhã: <strong>${r.qtd_aux_6h_manha || 0}</strong></span>
               <span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">6h Tarde: <strong>${r.qtd_aux_6h_tarde || 0}</strong></span>`;

        document.getElementById("det-rel-conteudo").innerHTML = `
            <div style="display:flex; flex-direction:column; gap:16px;">
                <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:14px; padding:12px 16px;">
                    <span style="display:block; font-size:0.7rem; font-weight:800; text-transform:uppercase; color:#047857;">Enfermeiro(a) Responsável</span>
                    <strong style="display:block; font-size:0.9rem; color:#0f172a; margin-top:2px;">${_escaparHtmlProg(parsedObs.enfermeiro || "--")}</strong>
                </div>

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#334155; margin-bottom:10px;">
                        Dimensionamento da Equipe
                    </div>
                    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:12px; padding:12px 14px; margin-bottom:10px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                        <div>
                            <span style="font-size:0.74rem; font-weight:700; color:#64748b;">Total de Colaboradores Programados na Escala</span>
                            <strong style="display:block; font-size:1.5rem; font-weight:800; color:#0f172a; font-variant-numeric:tabular-nums;">${r.qtd_programados} colab.</strong>
                        </div>
                        <div style="display:flex; gap:8px; flex-wrap:wrap;">
                            ${badgesEscalaHtml}
                        </div>
                    </div>

                    <div class="prog-equipe-cards" style="margin-top:0;">
                        <div class="prog-mini-stat" style="background:#ffffff;">
                            <span class="prog-mini-lbl">Empréstimo</span>
                            <strong class="prog-mini-val val-red">-${r.qtd_emprestados}</strong>
                        </div>
                        <div class="prog-mini-stat" style="background:#ffffff;">
                            <span class="prog-mini-lbl">Recebidos</span>
                            <strong class="prog-mini-val val-green">+${r.qtd_recebidos}</strong>
                        </div>
                        <div class="prog-mini-stat stat-highlight">
                            <span class="prog-mini-lbl">Quadro Colaboradores</span>
                            <strong class="prog-mini-val val-blue">${r.qtd_efetivos}</strong>
                        </div>
                        <div class="prog-mini-stat" style="background:#eff6ff; border-color:#bfdbfe;">
                            <span class="prog-mini-lbl" style="color:#1e40af;">Solicitação HE</span>
                            <strong class="prog-mini-val" style="color:#1d4ed8;">${qtdHoraExtraSalva}</strong>
                        </div>
                    </div>

                    ${novosHtml}
                </div>

                ${blocoSolicitacaoHeHtml}

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div class="prog-lista-header">Movimentações de Equipe</div>
                    <div class="prog-rem-items">${remHtml}</div>
                </div>

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#334155; margin-bottom:10px;">
                        Ocupação de Leitos e Indicadores
                    </div>
                    <div class="prog-kpi-grid">
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos disponíveis</span>
                            <strong class="prog-kpi-val">${r.leitos_fisicos}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos bloqueados</span>
                            <strong class="prog-kpi-val">${r.leitos_bloqueados}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos operacionais</span>
                            <strong class="prog-kpi-val">${r.leitos_operacionais}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Pacientes internados</span>
                            <strong class="prog-kpi-val">${r.pacientes_internados}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos vagos</span>
                            <strong class="prog-kpi-val">${r.leitos_vagos}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Taxa de ocupação</span>
                            <strong class="prog-kpi-val">${formatarDecimalBR(r.taxa_ocupacao)}%</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Pacientes / colab.</span>
                            <strong class="prog-kpi-val">${formatarDecimalBR(r.pacientes_por_colaborador)}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos / colab.</span>
                            <strong class="prog-kpi-val">${formatarDecimalBR(r.leitos_por_colaborador)}</strong>
                        </div>
                    </div>
                </div>

                <div style="padding: 13px 16px; border-radius: 14px; background: #fffbeb; border: 1px solid #fde68a; font-size: 0.84rem; color: #78350f; line-height: 1.5;">
                    <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#92400e; margin-bottom:4px;">
                        Observações do Gestor
                    </div>
                    <div>${textoObsLivre}</div>
                </div>

                ${condutaGestorHtml}
            </div>
        `;

        const btnEditar = document.getElementById("btn-det-rel-editar");
        if (btnEditar) {
            btnEditar.onclick = async () => {
                fecharModalDetalheRelatorioProg();
                await alternarVisaoProgramacao("GERAR");
                document.getElementById("prog-filtro-unidade").value = "";
                filtrarSelectUnidadesProg();
                document.getElementById("prog-select-unidade").value = r.nome_unidade;
                document.getElementById("prog-data").value = r.data_iso;
                selecionarTurnoProgramacao(turnoNorm);
                irParaStepProgramacao(1, true);
            };
        }

        document.getElementById("modal-detalhe-relatorio-prog").style.display = "flex";
    }

    function fecharModalDetalheRelatorioProg() {
        document.getElementById("modal-detalhe-relatorio-prog").style.display = "none";
    }

    function iniciarPollingTempoRealBentoProg() {
        if (_timerRealtimeBentoProg) clearInterval(_timerRealtimeBentoProg);
        _timerRealtimeBentoProg = setInterval(() => {
            if (typeof temPermissaoUI === "function" && !temPermissaoUI("prog_consultar_relatorios")) {
                return;
            }
            const modalDetalhe = document.getElementById("modal-detalhe-relatorio-prog");
            const modalFechado = !modalDetalhe || modalDetalhe.style.display !== "flex";
            if (modalFechado) {
                carregarBentoRelatoriosProg(true, true);
            }
        }, 12000);
    }

    document.addEventListener("DOMContentLoaded", () => {
        if (document.getElementById("prog-select-unidade")) {
            carregarContextoProgramacao(true);
        }
        if (typeof temPermissaoUI === "function" && temPermissaoUI("prog_consultar_relatorios")) {
            carregarBentoRelatoriosProg(true, false);
        }
        iniciarPollingTempoRealBentoProg();
    });
</script>
```

### Arquivo: `app/views/html/solicitacoes_he.html`
```html
<section id="aba-solicitacoes-he" class="tab-content">
    <section class="premium-kpi-panel" style="border-top: 4px solid #1e3a8a;">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
            <div class="premium-kpi-header" style="margin-bottom:0; color:#1e3a8a;">
                Minhas Solicitações de Hora Extra • Quantidade de Horas
            </div>
            <span class="sol-he-live-pill">
                <span class="sol-he-live-dot"></span>
                <span>Tempo real ativo</span>
            </span>
        </div>

        <div class="premium-kpi-rings">
            <div class="premium-kpi-ring-card ring-pendente">
                <span class="premium-kpi-num" id="sol-he-kpi-pend">0</span>
                <span class="premium-kpi-lbl">HE em Análise</span>
            </div>
            <div class="premium-kpi-ring-card ring-analisada">
                <span class="premium-kpi-num" id="sol-he-kpi-aprov">0</span>
                <span class="premium-kpi-lbl">HE Aprovadas</span>
            </div>
            <div class="premium-kpi-ring-card ring-neutro">
                <span class="premium-kpi-num" id="sol-he-kpi-rec">0</span>
                <span class="premium-kpi-lbl">HE Recusadas</span>
            </div>
        </div>
        <div class="premium-kpi-footer-pill">Solicitações Direcionadas ao Meu Perfil • FUNFARME</div>
    </section>

    <div class="sol-he-toolbar">
        <div class="sol-he-title-wrap">
            <div class="sol-he-title-row">
                <h2 class="panel-title" style="margin-bottom:0;">Fila de Aprovação</h2>
            </div>
            <div class="sol-he-subtitle">
                Aprove ou recuse cada solicitação direcionada a você por turno e centro de custo
            </div>
        </div>

        <div class="sol-he-filters">
            <input
                type="text"
                id="inp-busca-sol-he"
                class="input-control"
                style="width:220px; min-height:40px; padding:7px 12px; font-size:0.82rem;"
                placeholder="Filtrar unidade ou solicitante..."
                oninput="filtrarCardsSolicitacoesHE()"
            >

            <select id="sel-sol-he-status" class="select-control" style="width:175px;" onchange="carregarSolicitacoesHoraExtraRoot()">
                <option value="PENDENTE" selected>Em Análise</option>
                <option value="APROVADA">Aprovadas</option>
                <option value="RECUSADA">Recusadas</option>
                <option value="TODOS">Todas</option>
            </select>

            <button type="button" id="btn-atualizar-sol-he" class="btn btn-outline btn-sm" onclick="carregarSolicitacoesHoraExtraRoot()">
                Atualizar
            </button>
        </div>
    </div>

    <div id="lista-solicitacoes-he-container" class="sol-he-grid">
        <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:55%;"></div><div class="skeleton-line" style="width:75%;"></div><div class="skeleton-box" style="height:46px;border-radius:10px;"></div></div>
        <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:55%;"></div><div class="skeleton-line" style="width:75%;"></div><div class="skeleton-box" style="height:46px;border-radius:10px;"></div></div>
    </div>
</section>

<div id="modal-responder-sol-he" class="modal-backdrop modal-top" onclick="fecharModalResponderSolHE()">
    <div class="modal-card" style="max-width:520px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="resp-sol-he-titulo">Responder Solicitação</h3>
                <div class="modal-info" id="resp-sol-he-subtitulo">--</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalResponderSolHE()">Fechar</button>
        </div>

        <form onsubmit="confirmarRespostaSolHE(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <input type="hidden" id="resp-sol-he-id">
            <input type="hidden" id="resp-sol-he-decisao">
            <input type="hidden" id="resp-sol-he-item-numero">
            <input type="hidden" id="resp-sol-he-unidade-alvo">

            <div id="box-opcoes-recusa-sol-he" style="display:none; flex-direction:column; gap:12px;">
                <div style="font-size:0.82rem; font-weight:800; color:#991b1b;">
                    Selecione a conduta obrigatória para cobertura do turno: *
                </div>

                <div class="sol-he-recusa-options">
                    <label class="sol-he-recusa-card">
                        <input type="radio" name="resp_conduta_recusa" value="REDIVIDIR_SETOR" onchange="aoMudarCondutaRecusaSolHE()">
                        <div class="sol-he-recusa-card-body">
                            <strong>1. Redivisão de setor</strong>
                            <span>A própria unidade reorganiza a equipe interna sem hora extra.</span>
                        </div>
                    </label>

                    <label class="sol-he-recusa-card">
                        <input type="radio" name="resp_conduta_recusa" value="REMANEJAMENTO_SETORES" onchange="aoMudarCondutaRecusaSolHE()">
                        <div class="sol-he-recusa-card-body">
                            <strong>2. Remanejamento entre setores</strong>
                            <span>Transferir colaborador de outro Centro de Custo (debita do setor de origem).</span>
                        </div>
                    </label>
                </div>

                <div id="box-cc-origem-recusa-sol-he" class="sol-he-cc-origin-box" style="display:none;">
                    <label for="inp-filtro-cc-origem-recusa" style="font-size:0.78rem; font-weight:800; color:#881337;">
                        De qual Centro de Custo / Unidade o colaborador será remanejado? *
                    </label>
                    <input
                        type="text"
                        id="inp-filtro-cc-origem-recusa"
                        class="input-control"
                        style="padding:8px 12px; font-size:0.82rem;"
                        placeholder="Filtrar Centro de Custo / Unidade de origem..."
                        oninput="filtrarSelectCCOrigemRecusaSolHE()"
                    >
                    <select id="sel-cc-origem-recusa-sol-he" class="select-control">
                        <option value="">Carregando Centros de Custo...</option>
                    </select>
                    <div style="font-size:0.73rem; color:#9f1239; font-weight:600; line-height:1.4;">
                        O sistema debitará automaticamente o colaborador do setor selecionado (mesmo que o gestor ainda não tenha programado o turno) e creditará nesta unidade.
                    </div>
                </div>
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="resp-sol-he-motivo">Parecer / Observação (opcional)</label>
                <textarea
                    id="resp-sol-he-motivo"
                    class="textarea-control"
                    style="min-height:76px;"
                    placeholder="Informe um parecer opcional para o gestor..."
                ></textarea>
            </div>

            <div class="modal-actions">
                <button type="button" class="btn btn-secondary" onclick="fecharModalResponderSolHE()">Cancelar</button>
                <button type="submit" id="btn-confirmar-resp-sol-he" class="btn btn-primary">Confirmar</button>
            </div>
        </form>
    </div>
</div>

<script>
    let _timerRealtimeSolHE = null;
    let _ultimoHashSolHE = "";
    let _unidadesCCOrigemCache = [];
    let _solicitacoesHECache = [];

    function _normSolHE(valor) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(valor);
        }
        return String(valor ?? "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _escaparHtmlSolHE(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _escaparAtributoJsSolHE(texto) {
        return String(texto ?? "")
            .replace(/\\/g, "\\\\")
            .replace(/'/g, "\\'")
            .replace(/"/g, "&quot;");
    }

    async function _garantirUnidadesCCOrigemSolHE() {
        if (_unidadesCCOrigemCache.length > 0) return _unidadesCCOrigemCache;

        try {
            const res = await fetch("/api/mapa-assistencial/agrupamentos", { cache: "no-store" });
            if (res.ok) {
                const d = await res.json();
                if (d.sucesso && Array.isArray(d.todas_unidades) && d.todas_unidades.length) {
                    _unidadesCCOrigemCache = d.todas_unidades
                        .map(nome => String(nome || "").trim())
                        .filter(Boolean)
                        .sort((a, b) => a.localeCompare(b, "pt-BR"));
                    return _unidadesCCOrigemCache;
                }
            }
        } catch (_) {}

        try {
            const resMapa = await fetch("/api/root/mapa-assistencial", { cache: "no-store" });
            if (resMapa.ok) {
                const dM = await resMapa.json();
                const listaMapa = dM.todas_unidades_nomes || (dM.unidades || []).map(u => u.nome_unidade);
                if (dM.sucesso && Array.isArray(listaMapa) && listaMapa.length) {
                    _unidadesCCOrigemCache = listaMapa
                        .map(nome => String(nome || "").trim())
                        .filter(Boolean)
                        .sort((a, b) => a.localeCompare(b, "pt-BR"));
                    return _unidadesCCOrigemCache;
                }
            }
        } catch (_) {}

        try {
            const ccs = await garantirCCsCarregados();
            if (Array.isArray(ccs) && ccs.length) {
                _unidadesCCOrigemCache = ccs
                    .map(c => String(c.nome || "").trim())
                    .filter(Boolean)
                    .sort((a, b) => a.localeCompare(b, "pt-BR"));
            }
        } catch (_) {}

        return _unidadesCCOrigemCache;
    }

    function filtrarSelectCCOrigemRecusaSolHE() {
        const sel = document.getElementById("sel-cc-origem-recusa-sol-he");
        if (!sel) return;
        const unidadeAlvo = (document.getElementById("resp-sol-he-unidade-alvo")?.value || "").trim();
        const termo = _normSolHE(document.getElementById("inp-filtro-cc-origem-recusa")?.value || "");
        const valorAtual = sel.value;

        const filtradas = _unidadesCCOrigemCache.filter(nome => {
            if (nome === unidadeAlvo) return false;
            if (!termo) return true;
            return _normSolHE(nome).includes(termo);
        });

        sel.innerHTML = '<option value="">Selecione o Centro de Custo / Unidade de saída...</option>' +
            filtradas.map(nome => `<option value="${_escaparHtmlSolHE(nome)}">${_escaparHtmlSolHE(nome)}</option>`).join("");

        if (valorAtual && filtradas.includes(valorAtual)) {
            sel.value = valorAtual;
        }
    }

    async function aoMudarCondutaRecusaSolHE() {
        const conduta = document.querySelector('input[name="resp_conduta_recusa"]:checked')?.value || "";
        const boxCC = document.getElementById("box-cc-origem-recusa-sol-he");
        if (!boxCC) return;

        if (conduta === "REMANEJAMENTO_SETORES") {
            boxCC.style.display = "flex";
            const sel = document.getElementById("sel-cc-origem-recusa-sol-he");
            if (sel) sel.innerHTML = '<option value="">Carregando Centros de Custo...</option>';
            await _garantirUnidadesCCOrigemSolHE();
            filtrarSelectCCOrigemRecusaSolHE();
        } else {
            boxCC.style.display = "none";
        }
    }

    function filtrarCardsSolicitacoesHE() {
        const termo = _normSolHE(document.getElementById("inp-busca-sol-he")?.value || "");
        const filtrada = termo
            ? _solicitacoesHECache.filter(s =>
                _normSolHE(s.nome_unidade).includes(termo) ||
                _normSolHE(s.solicitante_nome).includes(termo) ||
                _normSolHE(s.solicitante_cracha).includes(termo) ||
                _normSolHE(s.turno).includes(termo)
            )
            : _solicitacoesHECache;

        renderizarCardsSolicitacoesHE(filtrada);
    }

    function renderizarCardsSolicitacoesHE(lista) {
        const container = document.getElementById("lista-solicitacoes-he-container");
        if (!container) return;

        if (!lista.length) {
            container.innerHTML = '<div style="grid-column:1/-1; text-align:center; padding:36px; color:#64748b; background:#ffffff; border:1px solid #e2e8f0; border-radius:16px;">Nenhuma solicitação de hora extra direcionada ao seu perfil para este filtro.</div>';
            return;
        }

        container.innerHTML = lista.map(s => {
            const qtdPend = Number(s.qtd_pendentes_item || 0);
            const qtdAprov = Number(s.qtd_aprovadas_item || 0);
            const qtdRec = Number(s.qtd_recusadas_item || 0);

            let badgeSt = '<span class="status-pill pill-pendente">Em Análise</span>';
            if (qtdPend === 0 && qtdAprov > 0 && qtdRec > 0) {
                badgeSt = `<span class="status-pill" style="background:#dbeafe; color:#1e40af; border:1px solid #93c5fd;">${qtdAprov} Aprov • ${qtdRec} Rec</span>`;
            } else if (qtdPend === 0 && qtdAprov > 0) {
                badgeSt = '<span class="status-pill pill-analisada">Aprovada</span>';
            } else if (qtdPend === 0 && qtdRec > 0) {
                badgeSt = '<span class="status-pill pill-expirado">Recusada</span>';
            } else if (qtdPend > 0 && (qtdAprov > 0 || qtdRec > 0)) {
                badgeSt = `<span class="status-pill pill-pendente">${qtdAprov} Aprov • ${qtdPend} Análise</span>`;
            }

            const unidadeAttr = _escaparAtributoJsSolHE(s.nome_unidade);
            const unidadeHtml = _escaparHtmlSolHE(s.nome_unidade);
            const dataBrHtml = _escaparHtmlSolHE(s.data_br);
            const turnoHtml = _escaparHtmlSolHE(s.turno);
            const solicitanteHtml = `${_escaparHtmlSolHE(s.solicitante_cracha)} - ${_escaparHtmlSolHE(s.solicitante_nome)}`;
            const aprovadorHtml = _escaparHtmlSolHE(s.aprovador_nome);

            const justsHtml = (s.justificativas || []).map(j => {
                const stItem = (j.status || "PENDENTE").toUpperCase();
                const numItem = String(j.numero || "01").padStart(2, "0");
                const numItemAttr = _escaparAtributoJsSolHE(numItem);
                let controleItemHtml = "";

                if (stItem === "PENDENTE") {
                    controleItemHtml = `
                        <div class="sol-he-item-actions">
                            <button type="button" class="sol-he-btn-mini aprovar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'APROVADA', '${unidadeAttr}', 1, '${numItemAttr}')">
                                Aprovar
                            </button>
                            <button type="button" class="sol-he-btn-mini recusar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'RECUSADA', '${unidadeAttr}', 1, '${numItemAttr}')">
                                Recusar
                            </button>
                        </div>
                    `;
                } else if (stItem === "APROVADA") {
                    controleItemHtml = `<span class="status-pill pill-analisada">Aprovada</span>`;
                } else {
                    controleItemHtml = `<span class="status-pill pill-expirado">Recusada</span>`;
                }

                let condutaBadgeHtml = "";
                if (stItem === "RECUSADA") {
                    const cond = String(j.conduta_recusa || "").toUpperCase();
                    const orig = String(j.unidade_origem_remanejamento || "").trim();
                    if (cond === "REDIVIDIR_SETOR") {
                        condutaBadgeHtml = `<div class="sol-he-item-conduta-tag">Conduta: Redividir setor</div>`;
                    } else if (cond === "REMANEJAMENTO_SETORES") {
                        condutaBadgeHtml = `<div class="sol-he-item-conduta-tag">Conduta: Remanejar de ${_escaparHtmlSolHE(orig || "outro setor")}</div>`;
                    }
                }

                const detalheResp = stItem !== "PENDENTE" && j.respondido_por
                    ? `<div class="sol-he-item-sub">Por ${_escaparHtmlSolHE(j.respondido_por)} em ${_escaparHtmlSolHE(j.respondido_em || "")}${j.motivo_resposta ? ` • "${_escaparHtmlSolHE(j.motivo_resposta)}"` : ""}</div>`
                    : "";

                return `
                    <div class="sol-he-item-row st-${stItem}">
                        <div class="sol-he-item-info">
                            <div class="sol-he-item-title">Solicitação ${_escaparHtmlSolHE(numItem)} • ${_escaparHtmlSolHE(j.justificativa)}</div>
                            ${condutaBadgeHtml}
                            ${detalheResp}
                        </div>
                        ${controleItemHtml}
                    </div>
                `;
            }).join("");

            const acoesLoteHtml = qtdPend > 1
                ? `
                    <div class="sol-he-batch-bar">
                        <button type="button" class="sol-he-btn-mini aprovar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'APROVADA', '${unidadeAttr}', ${qtdPend}, '')">
                            Aprovar Todas (${qtdPend})
                        </button>
                        <button type="button" class="sol-he-btn-mini recusar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'RECUSADA', '${unidadeAttr}', ${qtdPend}, '')">
                            Recusar Todas (${qtdPend})
                        </button>
                    </div>
                `
                : "";

            return `
                <article class="sol-he-card is-mine">
                    <div class="sol-he-card-top">
                        <div>
                            <div class="sol-he-unit-name">${unidadeHtml}</div>
                            <div class="sol-he-meta-line">${dataBrHtml} • ${turnoHtml} • Solicitante: ${solicitanteHtml}</div>
                        </div>
                        <div class="sol-he-badges">
                            <span class="sol-he-qty-pill">${Number(s.qtd_horas_extras)} ${Number(s.qtd_horas_extras) === 1 ? "Hora Extra" : "Horas Extras"}</span>
                            ${badgeSt}
                        </div>
                    </div>

                    <div class="sol-he-dest-box">
                        <span><strong>Aprovador:</strong> ${aprovadorHtml}</span>
                        <span class="sol-he-mine-tag">Direcionada a você</span>
                    </div>

                    <div class="sol-he-items-list">
                        ${justsHtml}
                    </div>

                    ${acoesLoteHtml}
                </article>
            `;
        }).join("");
    }

    async function carregarSolicitacoesHoraExtraRoot(silencioso = false) {
        const container = document.getElementById("lista-solicitacoes-he-container");
        const btnAtualizar = document.getElementById("btn-atualizar-sol-he");
        if (!container) return;

        const status = document.getElementById("sel-sol-he-status")?.value || "PENDENTE";

        if (!silencioso) {
            if (btnAtualizar) {
                btnAtualizar.disabled = true;
                btnAtualizar.classList.add("is-loading");
                btnAtualizar.innerText = "Atualizando...";
            }
            container.innerHTML = typeof window.gerarSkeletonCardsHtml === "function"
                ? window.gerarSkeletonCardsHtml(4)
                : '<div style="grid-column:1/-1; text-align:center; padding:32px; color:#64748b;">Carregando solicitações...</div>';
        }

        try {
            const res = await fetch(
                `/api/root/solicitacoes-hora-extra?status=${encodeURIComponent(status)}`,
                { cache: "no-store" }
            );
            if (!res.ok) {
                if (!silencioso) {
                    container.innerHTML = `<div style="grid-column:1/-1; text-align:center; padding:24px; color:#dc2626;">Erro HTTP ${res.status} ao carregar solicitações.</div>`;
                }
                return;
            }
            const d = await res.json();
            if (!d.sucesso) {
                if (!silencioso) {
                    container.innerHTML = `<div style="grid-column:1/-1; text-align:center; padding:24px; color:#dc2626;">${_escaparHtmlSolHE(d.mensagem)}</div>`;
                }
                return;
            }

            const r = d.resumo || {};
            const elPend = document.getElementById("sol-he-kpi-pend");
            const elAprov = document.getElementById("sol-he-kpi-aprov");
            const elRec = document.getElementById("sol-he-kpi-rec");

            if (elPend) elPend.innerText = r.pendentes ?? 0;
            if (elAprov) elAprov.innerText = r.aprovadas ?? 0;
            if (elRec) elRec.innerText = r.recusadas ?? 0;

            if (typeof atualizarBadgeNavSolicitacoesHE === "function") {
                atualizarBadgeNavSolicitacoesHE(r.pendentes ?? 0);
            }

            const lista = d.solicitacoes || [];
            const novoHash = JSON.stringify({ status, lista });
            if (silencioso && novoHash === _ultimoHashSolHE) {
                return;
            }
            _ultimoHashSolHE = novoHash;
            _solicitacoesHECache = lista;

            filtrarCardsSolicitacoesHE();
        } catch (err) {
            if (!silencioso) {
                container.innerHTML = '<div style="grid-column:1/-1; text-align:center; padding:24px; color:#dc2626;">Erro ao carregar solicitações.</div>';
            }
        } finally {
            if (!silencioso && btnAtualizar) {
                btnAtualizar.disabled = false;
                btnAtualizar.classList.remove("is-loading");
                btnAtualizar.innerText = "Atualizar";
            }
        }
    }

    function abrirModalResponderSolHE(solId, decisao, unidade, qtd, itemNumero = "") {
        document.getElementById("resp-sol-he-id").value = solId;
        document.getElementById("resp-sol-he-decisao").value = decisao;
        document.getElementById("resp-sol-he-item-numero").value = itemNumero || "";
        document.getElementById("resp-sol-he-unidade-alvo").value = unidade || "";
        document.getElementById("resp-sol-he-motivo").value = "";

        document.querySelectorAll('input[name="resp_conduta_recusa"]').forEach(r => { r.checked = false; });
        const inpFiltroCC = document.getElementById("inp-filtro-cc-origem-recusa");
        if (inpFiltroCC) inpFiltroCC.value = "";
        const boxCC = document.getElementById("box-cc-origem-recusa-sol-he");
        if (boxCC) boxCC.style.display = "none";

        const isAprov = decisao === "APROVADA";
        const boxOpcoesRecusa = document.getElementById("box-opcoes-recusa-sol-he");
        if (boxOpcoesRecusa) {
            boxOpcoesRecusa.style.display = isAprov ? "none" : "flex";
        }

        const alvoTitulo = itemNumero ? `Solicitação ${itemNumero}` : `${qtd} ${qtd === 1 ? "Hora Extra" : "Horas Extras"}`;
        document.getElementById("resp-sol-he-titulo").innerText = isAprov ? `Aprovar ${alvoTitulo}` : `Recusar ${alvoTitulo}`;
        document.getElementById("resp-sol-he-subtitulo").innerText = `${unidade} • ${alvoTitulo}`;

        const btn = document.getElementById("btn-confirmar-resp-sol-he");
        btn.className = isAprov ? "btn btn-success" : "btn btn-danger";
        btn.innerText = isAprov ? "Confirmar Aprovação" : "Confirmar Recusa";

        document.getElementById("modal-responder-sol-he").style.display = "flex";
    }

    function fecharModalResponderSolHE() {
        document.getElementById("modal-responder-sol-he").style.display = "none";
    }

    async function confirmarRespostaSolHE(e) {
        e.preventDefault();
        const solId = document.getElementById("resp-sol-he-id").value;
        const decisao = document.getElementById("resp-sol-he-decisao").value;
        const motivo = document.getElementById("resp-sol-he-motivo").value.trim();
        const itemNumero = document.getElementById("resp-sol-he-item-numero").value.trim();

        let condutaRecusa = "";
        let unidadeOrigemRem = "";

        if (decisao === "RECUSADA") {
            condutaRecusa = document.querySelector('input[name="resp_conduta_recusa"]:checked')?.value || "";
            if (!condutaRecusa) {
                mostrarToast("Selecione: Redivisão de setor ou Remanejamento entre setores.", true);
                return;
            }
            if (condutaRecusa === "REMANEJAMENTO_SETORES") {
                unidadeOrigemRem = (document.getElementById("sel-cc-origem-recusa-sol-he")?.value || "").trim();
                if (!unidadeOrigemRem) {
                    mostrarToast("Selecione de qual Centro de Custo / Unidade o colaborador será remanejado.", true);
                    return;
                }
            }
        }

        const btn = document.getElementById("btn-confirmar-resp-sol-he");
        const txtOrig = btn.innerText;
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Salvando...";

        try {
            const res = await fetch(`/api/root/solicitacoes-hora-extra/${solId}/responder`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    decisao,
                    motivo,
                    item_numero: itemNumero !== "" ? itemNumero : null,
                    conduta_recusa: condutaRecusa || null,
                    unidade_origem_remanejamento: unidadeOrigemRem || null,
                }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalResponderSolHE();
                _ultimoHashSolHE = "";
                await carregarSolicitacoesHoraExtraRoot();
            }
        } catch (err) {
            mostrarToast("Erro ao registrar decisão.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = txtOrig;
        }
    }

    function iniciarPollingTempoRealSolHE() {
        if (_timerRealtimeSolHE) clearInterval(_timerRealtimeSolHE);
        _timerRealtimeSolHE = setInterval(() => {
            const abaSol = document.getElementById("aba-solicitacoes-he");
            const modalResp = document.getElementById("modal-responder-sol-he");
            const modalAberto = modalResp && modalResp.style.display === "flex";

            if (abaSol && abaSol.classList.contains("active") && !modalAberto) {
                carregarSolicitacoesHoraExtraRoot(true);
            } else if (!modalAberto && typeof temPermissaoUI === "function" && temPermissaoUI("solicitacoes_he_aprovar")) {
                carregarSolicitacoesHoraExtraRoot(true);
            }
        }, 10000);
    }

    document.addEventListener("DOMContentLoaded", () => {
        if (typeof temPermissaoUI === "function" && temPermissaoUI("solicitacoes_he_aprovar")) {
            carregarSolicitacoesHoraExtraRoot(true);
        }
        iniciarPollingTempoRealSolHE();
    });
</script>
```

### Arquivo: `app/views/html/visao_global.html`
```html
<style>
    @keyframes anShakeErro {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-4px); }
        75% { transform: translateX(4px); }
    }
    .campo-erro-destaque {
        border: 2px solid #dc2626 !important;
        background-color: #fef2f2 !important;
        border-radius: 12px;
        box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.16) !important;
        animation: anShakeErro 0.25s ease;
    }
    .choice-cards-grid.campo-erro-destaque {
        padding: 6px;
    }
</style>

<section id="aba-faltas" class="tab-content active">
    <div class="panel">
        <div class="panel-header">
            <h2 class="panel-title" id="titulo-aba-faltas">{{ 'Visão Global por Gestor' if tem_perm('faltas_visao_global') else 'Análise de Faltas' }}</h2>
            <div class="filters-row">
                <button type="button" id="btn-atualizar-faltas" class="btn btn-primary" onclick="carregarFaltas()">Atualizar</button>
            </div>
        </div>

        {% if not (escopo_global_ativo is defined and escopo_global_ativo()) %}
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:9px 14px; margin-bottom:14px; font-size:0.8rem; color:#334155;">
            <strong style="color:var(--funfarme-blue);">Meus Centros de Custo:</strong>
            <span id="lbl-gestor-ccs-vinculados">Carregando...</span>
        </div>
        {% endif %}

        <div id="banner-gestor-selecionado" class="gestor-detalhe-banner">
            <div>
                <strong id="lbl-vg-gestor-nome" style="color:var(--funfarme-blue); font-size:0.95rem;">--</strong>
                <div id="lbl-vg-gestor-resumo" style="font-size:0.78rem; color:#334155; margin-top:2px;">--</div>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
                <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalHistoricoGestor()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                    Histórico
                </button>
                <button type="button" class="btn btn-primary btn-sm" onclick="voltarListaGestoresGlobal()">← Voltar para Gestores</button>
            </div>
        </div>

        <div id="barra-ferramentas-ocorrencias" class="ocorrencias-toolbar {{ 'is-hidden' if tem_perm('faltas_visao_global') else '' }}">
            <div class="toolbar-group-filters">
                <input type="text" id="filtro-busca" class="input-control" placeholder="Buscar nome, crachá ou cargo..." oninput="filtrarTabelaFaltas()">
                <select id="filtro-status" class="select-control" onchange="aoMudarFiltroStatus()">
                    <option value="PENDENTE" selected>Pendentes</option>
                    <option value="ANALISADA">Analisadas</option>
                </select>
            </div>
            <div class="toolbar-group-actions">
                {% if not tem_perm('faltas_visao_global') %}
                <button type="button" class="btn btn-outline" onclick="abrirModalHistoricoGestor()">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                    Histórico
                </button>
                {% endif %}
                <button type="button" id="btn-buscar-outro-setor" class="btn btn-outline" onclick="abrirModalPuxarColaborador()">Buscar de Outro Setor</button>
            </div>
        </div>

        <div id="grid-gestores-global" class="gestores-global-grid" style="display:none;"></div>

        <div id="grid-faltas-bento" class="bento-ocorrencias-grid">
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
            <div class="skeleton-card" aria-hidden="true"><div class="skeleton-line" style="width:65%;"></div><div class="skeleton-line" style="width:45%;"></div><div class="skeleton-box" style="height:44px;border-radius:10px;"></div></div>
        </div>
    </div>
</section>

<!-- MODAL HISTÓRICO DE MOVIMENTAÇÕES -->
<div id="modal-historico-gestor" class="modal-backdrop" onclick="fecharModalHistoricoGestor()">
    <div class="modal-card modal-lg" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3>Histórico de Movimentações</h3>
                <div class="modal-info" id="hist-gestor-subtitulo">--</div>
            </div>
            <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                <input type="text" id="filtro-hist-gestor" class="input-control" style="padding:7px 11px; font-size:0.8rem;" placeholder="Filtrar colaborador, autor ou ação..." oninput="filtrarHistoricoGestor()">
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalHistoricoGestor()">Fechar</button>
            </div>
        </div>
        <div class="modal-body-scroll table-wrapper">
            <table>
                <thead>
                    <tr>
                        <th style="width: 135px;">Data / Hora</th>
                        <th style="width: 155px;">Movimentação</th>
                        <th>Colaborador</th>
                        <th style="width: 105px;">Data Falta</th>
                        <th>Setor</th>
                        <th>Executado por</th>
                        <th>Detalhe / Motivo</th>
                    </tr>
                </thead>
                <tbody id="tbody-historico-gestor">
                    <tr><td colspan="7" style="text-align:center; color:#64748b;">Carregando histórico...</td></tr>
                </tbody>
            </table>
        </div>
    </div>
</div>

<!-- MODAL DETALHES, MOVER CC, DEVOLVER CC & DESFAZER ANÁLISE -->
<div id="modal-detalhes-ocorrencia" class="modal-backdrop" onclick="fecharModalDetalhesOcorrencia()">
    <div class="modal-card" onclick="event.stopPropagation()">
        <div class="modal-header">
            <h3>Detalhes da Ocorrência</h3>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalDetalhesOcorrencia()">Fechar</button>
        </div>
        <div class="detalhe-hero">
            <div class="detalhe-hero-avatar" id="det-hero-avatar"></div>
            <div style="min-width: 0; flex: 1;">
                <div style="font-size: 1rem; font-weight: 800;" id="det-nome">--</div>
                <div style="font-size: 0.8rem; color: var(--text-muted); font-weight: 600; margin-top: 2px;" id="det-cargo">--</div>
            </div>
            <div id="det-status-badge"></div>
        </div>
        <div class="detalhe-grid">
            <div class="detalhe-item"><div class="detalhe-item-label">Crachá</div><div class="detalhe-item-val" id="det-cracha">--</div></div>
            <div class="detalhe-item"><div class="detalhe-item-label">Data da Ocorrência</div><div class="detalhe-item-val" id="det-data">--</div></div>
            <div class="detalhe-item" style="grid-column: 1 / -1;"><div class="detalhe-item-label">Centro de Custo Atual</div><div class="detalhe-item-val" id="det-cc">--</div></div>
        </div>

        <div id="det-movimentado-box" style="display:none; background:#eef2ff; border:1.5px solid #818cf8; border-radius:12px; padding:11px 14px; font-size:0.81rem; color:#312e81; font-weight:700; margin-bottom: 12px; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap;">
            <span id="lbl-det-movimentado">--</span>
            <button type="button" class="btn btn-warning btn-sm" id="btn-devolver-cc" onclick="solicitarDevolucaoCC()">Devolver CC</button>
        </div>

        <div id="det-auditoria-box" style="display:none; background:#ecfdf5; border:1px solid #a7f3d0; border-radius:12px; padding:12px 14px; font-size:0.82rem; color:#065f46; line-height:1.45; margin-bottom: 12px;"></div>

        <div id="det-desfazer-box" class="desfazer-motivo-box">
            <label for="input-motivo-desfazer" style="display:block; font-size:0.82rem; font-weight:700; color:#b91c1c; margin-bottom:6px;">
                Qual o motivo de estar desfazendo esta análise? *
            </label>
            <textarea id="input-motivo-desfazer" class="textarea-control" style="min-height:70px; margin-bottom:10px;" placeholder="Ex: Lançamento incorreto, troca de informação do gestor..." oninput="limparErroAnalise(this)"></textarea>
            <div style="display:flex; justify-content:flex-end; gap:8px;">
                <button type="button" class="btn btn-secondary btn-sm" onclick="toggleDesfazerBox(false)">Cancelar</button>
                <button type="button" class="btn btn-danger btn-sm" id="btn-confirmar-desfazer" onclick="confirmarDesfazerAnalise()">Confirmar Desfazer</button>
            </div>
        </div>

        <div id="det-acoes-analisada-bar" class="modal-actions" style="display:none; justify-content:flex-end;">
            <button type="button" class="btn btn-danger" id="btn-abrir-desfazer" onclick="toggleDesfazerBox(true)">Desfazer</button>
        </div>

        <div id="det-mover-cc-box" class="mover-cc-box">
            <label style="display:block; font-size:0.82rem; font-weight:700; color:var(--funfarme-blue); margin-bottom:8px;">Enviar ocorrência para qual Centro de Custo?</label>
            <input type="text" id="input-busca-cc-destino" class="input-control" style="width: 100%; margin-bottom: 8px;" placeholder="Filtrar setor de destino..." oninput="filtrarSelectCCDestino()">
            <select id="select-cc-destino" class="select-control" style="width: 100%; margin-bottom: 10px;" onchange="limparErroAnalise(this)"></select>
            <div style="display:flex; justify-content:flex-end; gap:8px;">
                <button type="button" class="btn btn-secondary btn-sm" onclick="toggleMoverCCBox(false)">Cancelar</button>
                <button type="button" class="btn btn-primary btn-sm" id="btn-confirmar-mover-cc" onclick="confirmarMoverCentroCusto()">Confirmar Transferência</button>
            </div>
        </div>

        <div id="det-acoes-bar" class="modal-actions">
            <button type="button" class="btn btn-outline" id="btn-abrir-mover-cc" onclick="toggleMoverCCBox(true)">Mover Centro de Custo</button>
            <button type="button" class="btn btn-primary" id="btn-iniciar-analise-det">Analisar Falta</button>
        </div>
    </div>
</div>

<!-- MODAL BUSCAR EXTERNA -->
<div id="modal-puxar-colaborador" class="modal-backdrop" onclick="fecharModalPuxarColaborador()">
    <div class="modal-card" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div><h3>Buscar Colaborador de Outro Setor</h3><div class="modal-info">Traga uma ocorrência pendente de outro setor</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalPuxarColaborador()">Fechar</button>
        </div>
        <div class="field-group" style="margin-bottom: 12px;">
            <label for="input-busca-externa">Pesquisar por Crachá ou Nome *</label>
            <input type="text" id="input-busca-externa" class="input-control" placeholder="Digite o crachá ou nome..." autocomplete="off" oninput="buscarOcorrenciasExternasDebounced()">
        </div>
        <div id="lista-ocorrencias-externas" class="modal-body-scroll" style="max-height: 260px; display: flex; flex-direction: column; gap: 8px;"></div>
        <div id="box-destino-puxar" class="mover-cc-box" style="margin-top: 14px;">
            <div style="font-size:0.83rem; margin-bottom: 8px;" id="lbl-resumo-puxar">--</div>
            <div class="field-group" style="margin-bottom: 10px;">
                <label for="select-meu-cc-destino">Alocar em qual Centro de Custo? *</label>
                <select id="select-meu-cc-destino" class="select-control"></select>
            </div>
            <div style="display:flex; justify-content:flex-end; gap:8px;">
                <button type="button" class="btn btn-secondary btn-sm" onclick="cancelarSelecaoPuxar()">Cancelar</button>
                <button type="button" class="btn btn-success btn-sm" id="btn-confirmar-puxar" onclick="confirmarPuxarColaborador()">Trazer para Meu Setor</button>
            </div>
        </div>
    </div>
</div>

<!-- MODAL ANÁLISE OPERACIONAL -->
<div id="modal-analise" class="modal-backdrop">
    <div class="modal-card" style="overflow-x: hidden;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div><h3>Análise Operacional</h3><div class="modal-info" id="modal-subtitulo">Colaborador • Data</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalAnalise()">Fechar</button>
        </div>
        <div class="progress-container">
            <div class="progress-header">
                <span class="progress-step-label" id="lbl-progresso-etapa">Etapa 1 de 4</span>
                <span class="progress-pct-badge" id="lbl-progresso-pct">25% concluído</span>
            </div>
            <div class="progress-track"><div class="progress-fill" id="barra-progresso-fill" style="width: 25%;"></div></div>
        </div>
        <form id="form-analise-falta" onsubmit="event.preventDefault(); return false;" class="modal-body-scroll" style="overflow-x: hidden; max-width: 100%; box-sizing: border-box;">
            <input type="hidden" id="analise-ocorrencia-id">
            <input type="hidden" id="analise-faltante-id">
            <input type="hidden" id="analise-faltante-cc-codigo">
            <input type="hidden" id="cobridor-colaborador-id">
            <input type="hidden" id="hidden-autorizador-he-nome">

            <!-- ETAPA 1 -->
            <div id="an-step-pane-1" class="step-pane active" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; box-sizing: border-box;">
                    <div class="single-question-title">1. Ausência programada pelo supervisor?</div>
                    <div id="grid-q-programada" class="choice-cards-grid">
                        <label class="choice-card"><input type="radio" name="q_programada" value="1" onchange="limparErroAnalise('grid-q-programada'); atualizarAcaoStep1()"><span>Sim</span></label>
                        <label class="choice-card"><input type="radio" name="q_programada" value="0" onchange="limparErroAnalise('grid-q-programada'); atualizarAcaoStep1()"><span>Não</span></label>
                    </div>
                </div>
                <div class="modal-actions" style="justify-content: flex-end;">
                    <button type="button" class="btn btn-secondary" onclick="fecharModalAnalise()">Cancelar</button>
                    <button type="button" class="btn btn-primary" id="btn-analise-step1-next" onclick="avancarDoStep1()">Próximo</button>
                    <button type="button" class="btn btn-success" id="btn-step1-salvar" style="display:none;" onclick="salvarAnaliseCompleta()">Salvar e Finalizar</button>
                </div>
            </div>

            <!-- ETAPA 2 -->
            <div id="an-step-pane-2" class="step-pane" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; box-sizing: border-box;">
                    <div class="single-question-title">2. A falta foi comunicada com 2h de antecedência?</div>
                    <div id="grid-q-comunicada" class="choice-cards-grid">
                        <label class="choice-card"><input type="radio" name="q_comunicada" value="1" onchange="limparErroAnalise('grid-q-comunicada')"><span>Sim</span></label>
                        <label class="choice-card"><input type="radio" name="q_comunicada" value="0" onchange="limparErroAnalise('grid-q-comunicada')"><span>Não</span></label>
                    </div>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn btn-secondary" onclick="irStepAnalise(1)">Voltar</button>
                    <button type="button" class="btn btn-primary" onclick="avancarDoStep2()">Próximo</button>
                </div>
            </div>

            <!-- ETAPA 3 -->
            <div id="an-step-pane-3" class="step-pane" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; box-sizing: border-box;">
                    <div class="single-question-title">3. Foi autorizado horas extras para a cobertura?</div>
                    <div id="grid-q-aut-he" class="choice-cards-grid">
                        <label class="choice-card"><input type="radio" name="q_aut_he" value="1" onchange="limparErroAnalise('grid-q-aut-he'); atualizarSubpergunta3a()"><span>Sim</span></label>
                        <label class="choice-card"><input type="radio" name="q_aut_he" value="0" onchange="limparErroAnalise('grid-q-aut-he'); atualizarSubpergunta3a()"><span>Não</span></label>
                    </div>

                    <div id="bloco-pergunta-3a" class="sub-question-block" style="max-width: 100%; box-sizing: border-box;">
                        <div class="sub-question-title">3a. Quem autorizou?</div>
                        <div id="grid-q-tipo-autorizador" class="choice-cards-grid" style="margin-bottom: 12px;">
                            <label class="choice-card">
                                <input type="radio" name="q_tipo_autorizador" value="PLANTAO_ADM" onchange="limparErroAnalise('grid-q-tipo-autorizador'); aoMudarTipoAutorizador()">
                                <span>Plantão Administrativo</span>
                            </label>
                            <label class="choice-card">
                                <input type="radio" name="q_tipo_autorizador" value="COORDENACAO" onchange="limparErroAnalise('grid-q-tipo-autorizador'); aoMudarTipoAutorizador()">
                                <span>GER/COORD/SUP</span>
                            </label>
                        </div>

                        <div id="box-select-autorizador" class="field-group" style="display:none; margin-bottom: 16px; max-width: 100%; min-width: 0;">
                            <label id="lbl-select-autorizador" for="select-autorizador-he" style="font-size:0.82rem; font-weight:700; color:#334155;">Selecione o responsável *</label>
                            <select id="select-autorizador-he" class="select-control" style="width: 100%; max-width: 100%; min-width: 0; box-sizing: border-box; text-overflow: ellipsis;" onchange="limparErroAnalise(this); aoSelecionarAutorizador()">
                                <option value="">Selecione...</option>
                            </select>
                        </div>

                        <div id="bloco-pergunta-3b" style="display:none; padding-top: 14px; border-top: 1px dashed #cbd5e1; max-width: 100%; box-sizing: border-box;">
                            <div class="sub-question-title">3b. Conseguiu cobertura para esta ausência?</div>
                            <div id="grid-q-cons-he" class="choice-cards-grid">
                                <label class="choice-card"><input type="radio" name="q_cons_he" value="1" onchange="limparErroAnalise('grid-q-cons-he'); atualizarCampoCobridor3a()"><span>Sim</span></label>
                                <label class="choice-card"><input type="radio" name="q_cons_he" value="0" onchange="limparErroAnalise('grid-q-cons-he'); atualizarCampoCobridor3a()"><span>Não</span></label>
                            </div>

                            <div class="cobertura-box" id="box-origem-cobertura" style="max-width: 100%; box-sizing: border-box;">
                                <label class="cobertura-label" for="input-busca-cobridor">Informe o crachá ou nome de quem cobriu *</label>
                                <div class="autocomplete-wrap" style="max-width: 100%;">
                                    <input type="text" id="input-busca-cobridor" class="input-control" style="width: 100%; box-sizing: border-box;" placeholder="Digite o crachá ou nome..." autocomplete="off" oninput="limparErroAnalise(this); buscarCobridorDebounced()">
                                    <div id="lista-resultados-cobridor" class="autocomplete-results"></div>
                                </div>
                                <div id="card-cobridor-selecionado" class="cobridor-selecionado-card">
                                    <div class="cobridor-selecionado-info"><strong id="lbl-cobridor-nome">--</strong><span id="lbl-cobridor-cc">--</span></div>
                                    <button type="button" class="btn btn-secondary btn-sm" onclick="limparCobridorSelecionado()">Trocar</button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn btn-secondary" onclick="irStepAnalise(2)">Voltar</button>
                    <button type="button" class="btn btn-primary" id="btn-step3-next" onclick="avancarDoStep3()">Próximo</button>
                    <button type="button" class="btn btn-success" id="btn-step3-salvar" style="display:none;" onclick="salvarAnaliseCompleta()">Salvar e Finalizar</button>
                </div>
            </div>

            <!-- ETAPA 4: REDIMENSIONAMENTO INTERNO OU REMANEJAMENTO ENTRE SETORES -->
            <div id="an-step-pane-4" class="step-pane" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; overflow: hidden; box-sizing: border-box;">
                    <div class="single-question-title">4. Adequação da equipe na ausência</div>
                    <div id="grid-q-tipo-adequacao" class="choice-cards-grid">
                        <label class="choice-card" style="min-width: 0;">
                            <input type="radio" name="q_tipo_adequacao" value="INTERNO" onchange="limparErroAnalise('grid-q-tipo-adequacao'); atualizarDetalhesStep4()">
                            <span>Redimensionamento interno</span>
                        </label>
                        <label class="choice-card" style="min-width: 0;">
                            <input type="radio" name="q_tipo_adequacao" value="REMANEJAMENTO" onchange="limparErroAnalise('grid-q-tipo-adequacao'); atualizarDetalhesStep4()">
                            <span>Remanejamento entre setores</span>
                        </label>
                    </div>

                    <!-- OPÇÃO A: REDIMENSIONAMENTO INTERNO -->
                    <div id="box-adequacao-interno" class="redivisao-detalhes-box" style="max-width: 100%; box-sizing: border-box;">
                        <div class="redivisao-grid">
                            <div class="field-group" style="min-width: 0;">
                                <label for="input-qtd-pacientes">Número de Pacientes *</label>
                                <input type="number" id="input-qtd-pacientes" class="input-control" style="width: 100%; box-sizing: border-box;" min="1" step="1" placeholder="Ex: 18" oninput="limparErroAnalise(this)">
                            </div>
                            <div class="field-group" style="min-width: 0;">
                                <label for="input-qtd-colaboradores">Número de Colaboradores *</label>
                                <input type="number" id="input-qtd-colaboradores" class="input-control" style="width: 100%; box-sizing: border-box;" min="1" step="1" placeholder="Ex: 4" oninput="limparErroAnalise(this)">
                            </div>
                        </div>
                    </div>

                    <!-- OPÇÃO B: REMANEJAMENTO ENTRE SETORES -->
                    <div id="box-adequacao-remanejamento" class="redivisao-detalhes-box" style="max-width: 100%; overflow: hidden; box-sizing: border-box;">
                        <div style="display: grid; grid-template-columns: 105px minmax(0, 1fr); gap: 10px; align-items: end; margin-bottom: 10px;">
                            <div class="field-group" style="margin-bottom: 0; min-width: 0;">
                                <label for="input-qtd-colab-remanejado">Qtd. Colab. *</label>
                                <input type="number" id="input-qtd-colab-remanejado" class="input-control" style="width: 100%; box-sizing: border-box;" min="1" step="1" value="1" placeholder="1" oninput="limparErroAnalise(this)">
                            </div>

                            <div class="field-group" style="margin-bottom: 0; min-width: 0;">
                                <label for="input-filtro-cc-remanejamento">Filtrar Centro de Custo</label>
                                <input type="text" id="input-filtro-cc-remanejamento" class="input-control" style="width: 100%; box-sizing: border-box;" placeholder="Código ou nome..." oninput="filtrarSelectCCRemanejamento()">
                            </div>
                        </div>

                        <div class="field-group" style="margin-bottom: 10px; min-width: 0; max-width: 100%;">
                            <label for="select-cc-origem-remanejamento">Centro de Custo de origem (de quem veio) *</label>
                            <select id="select-cc-origem-remanejamento" class="select-control" style="width: 100%; max-width: 100%; min-width: 0; box-sizing: border-box; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;" onchange="limparErroAnalise(this)"></select>
                        </div>

                        <button type="button" class="btn btn-outline btn-sm" style="width: 100%; justify-content: center; margin-bottom: 12px;" onclick="adicionarCCRemanejamentoFalta()">
                            + Adicionar Centro de Custo
                        </button>

                        <div id="wrap-lista-ccs-remanejados" style="display: none; border-top: 1px dashed #cbd5e1; padding-top: 10px; max-width: 100%;">
                            <div style="display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; flex-wrap: wrap;">
                                <span style="font-size: 0.78rem; font-weight: 700; color: #475569;">Centros de Custo adicionados:</span>
                                <span id="lbl-total-colab-remanejados" class="status-pill pill-analisada" style="font-size: 0.72rem;">Total: 0 colab.</span>
                            </div>
                            <div id="lista-ccs-remanejados" style="display: flex; flex-direction: column; gap: 6px; max-width: 100%;"></div>
                        </div>
                    </div>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn btn-secondary" onclick="irStepAnalise(3)">Voltar</button>
                    <button type="button" class="btn btn-success" id="btn-step4-salvar" onclick="salvarAnaliseCompleta()">Salvar e Finalizar</button>
                </div>
            </div>
        </form>
    </div>
</div>

<script>
    let LISTA_PLANTAO_ADM = [
        "Ana Paula Augusto Valverde",
        "Débora Augusto Valverde",
        "Janaina Souza de Lima",
        "Kátia Luciana Franca Pereira",
        "Rafaela Marqui",
        "Suzilene Ribeiro",
        "Juliane Cristina Souza Ferraroni"
    ];

    let LISTA_COORDENACAO = [
        "Rafaela Marqui",
        "Ana Paula Valverde",
        "Bruna Barozzi",
        "Débora Valverde",
        "Paula Vasconcelos",
        "Angelica Botozzo",
        "Daniele Pontão",
        "Gedalia Pettinelli",
        "Samantha Melara",
        "Cleber Candido"
    ];

    function _normFaltas(valor) {
        if (typeof window.normalizarTextoBusca === "function") {
            return window.normalizarTextoBusca(valor);
        }
        return String(valor || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .replace(/\s+/g, " ")
            .trim();
    }

    function _skeletonCardsFaltas(qtd = 6) {
        if (typeof window.gerarSkeletonCardsHtml === "function") {
            return window.gerarSkeletonCardsHtml(qtd);
        }
        return '<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:24px;">Carregando...</div>';
    }

    function _isVisaoGlobalFaltas() {
        return typeof temPermissaoUI === "function"
            ? temPermissaoUI("faltas_visao_global")
            : (PERFIL_LOGADO === "ROOT");
    }

    async function carregarListasAutorizacaoFaltas() {
        try {
            const res = await fetch("/api/listas-autorizacao", { cache: "no-store" });
            if (!res.ok) return;
            const d = await res.json();
            if (d.sucesso) {
                if (Array.isArray(d.PLANTAO_ADM) && d.PLANTAO_ADM.length) {
                    LISTA_PLANTAO_ADM = d.PLANTAO_ADM;
                }
                if (Array.isArray(d.COORDENACAO) && d.COORDENACAO.length) {
                    LISTA_COORDENACAO = d.COORDENACAO;
                }
            }
        } catch (err) {
            console.error("Erro ao carregar listas de autorização:", err);
        }
    }

    let listaFaltasCache = [];
    let listaGestoresGlobal = [], gestorSelecionadoGlobal = null;
    let usuarioProprioId = null;
    let listaHistoricoGestorCache = [];
    let cobridorSelecionadoObj = null;
    let autorizadorHeSelecionadoAtual = "";
    let listaCCsRemanejadosFalta = [];
    let ocorrenciaDetalheAtual = null, ocorrenciaExternaSelecionada = null;
    let timerBuscaCobridor = null, timerBuscaExterna = null;
    let dataOcorrenciaAtual = "", faltanteCrachaAtual = "";
    let _abortControllerFaltas = null;

    function marcarErroAnalise(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (!el) return;
        el.classList.remove("campo-erro-destaque");
        void el.offsetWidth;
        el.classList.add("campo-erro-destaque");
        if (typeof el.focus === "function") el.focus();
    }

    function limparErroAnalise(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (el) el.classList.remove("campo-erro-destaque");
    }

    function limparTodosErrosAnalise() {
        document.querySelectorAll(".campo-erro-destaque").forEach(el => el.classList.remove("campo-erro-destaque"));
    }

    function atualizarVisibilidadeFiltrosRoot(exibir) {
        if (!_isVisaoGlobalFaltas()) return;
        const barra = document.getElementById("barra-ferramentas-ocorrencias");
        if (barra) barra.classList.toggle("is-hidden", !exibir);
    }

    function aoMudarFiltroStatus() {
        if (_isVisaoGlobalFaltas() && gestorSelecionadoGlobal) {
            aplicarFiltroNoGestorSelecionado();
            return;
        }
        carregarFaltas();
    }

    function voltarListaGestoresGlobal() {
        gestorSelecionadoGlobal = null;
        atualizarVisibilidadeFiltrosRoot(false);
        document.getElementById("banner-gestor-selecionado").style.display = "none";
        document.getElementById("grid-faltas-bento").style.display = "none";
        document.getElementById("grid-gestores-global").style.display = "grid";
        renderizarGestoresVisaoGlobal(listaGestoresGlobal);
    }

    function selecionarGestorVisaoGlobal(gestorId) {
        const g = listaGestoresGlobal.find(item => item.id === gestorId);
        if (!g) return;
        gestorSelecionadoGlobal = g;

        atualizarVisibilidadeFiltrosRoot(true);
        document.getElementById("grid-gestores-global").style.display = "none";
        document.getElementById("banner-gestor-selecionado").style.display = "flex";
        document.getElementById("lbl-vg-gestor-nome").innerText = `${g.nome} (Crachá ${g.cracha})`;
        const ccsTexto = (g.centros_custo || []).join(" • ") || "Sem CC vinculado";
        document.getElementById("lbl-vg-gestor-resumo").innerText =
            `Análises feitas: ${g.analises_feitas} • Pendentes: ${g.pendentes} | Setores: ${ccsTexto}`;

        document.getElementById("grid-faltas-bento").style.display = "grid";
        aplicarFiltroNoGestorSelecionado();
    }

    function aplicarFiltroNoGestorSelecionado() {
        if (!gestorSelecionadoGlobal) return;
        const status = document.getElementById("filtro-status").value;
        const termo = _normFaltas(document.getElementById("filtro-busca").value || "");

        let itens = (gestorSelecionadoGlobal.ocorrencias || []).filter(o => o.status === status);
        if (termo) {
            itens = itens.filter(f =>
                _normFaltas(f.colaborador_nome).includes(termo) ||
                _normFaltas(f.cracha).includes(termo) ||
                _normFaltas(f.data_ocorrencia).includes(termo) ||
                _normFaltas(f.cargo || "").includes(termo) ||
                _normFaltas(f.centro_custo).includes(termo)
            );
        }
        listaFaltasCache = itens;
        renderizarBentoFaltas(itens);
    }

    function renderizarGestoresVisaoGlobal(lista) {
        const grid = document.getElementById("grid-gestores-global");
        if (!lista.length) {
            grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:24px;">Nenhum gestor encontrado.</div>';
            return;
        }

        grid.innerHTML = lista.map(g => {
            const ccsLista = g.centros_custo || [];
            const ccsHtml = ccsLista.length
                ? `<div style="margin-top:6px; display:flex; flex-wrap:wrap; gap:4px;">
                       ${ccsLista.map(cc => `<span style="font-size:0.68rem; font-weight:700; padding:2px 8px; border-radius:999px; background:#eff6ff; color:#1e40af; border:1px solid #bfdbfe;">${cc}</span>`).join("")}
                   </div>`
                : '<div style="font-size:0.72rem; color:#94a3b8; margin-top:4px;">Sem CC vinculado</div>';

            return `
                <div class="gestor-global-card" tabindex="0" role="button" onclick="selecionarGestorVisaoGlobal(${g.id})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();selecionarGestorVisaoGlobal(${g.id});}" title="Clique para ver análises e pendências deste gestor">
                    <div>
                        <div class="gestor-global-nome">${g.nome}</div>
                        <div class="gestor-global-sub">Crachá: ${g.cracha}</div>
                        ${ccsHtml}
                    </div>
                    <div class="gestor-global-stats">
                        <div class="gestor-stat-box gestor-stat-feitas">
                            <span class="gestor-stat-num">${g.analises_feitas}</span>
                            <span class="gestor-stat-lbl">Análises Feitas</span>
                        </div>
                        <div class="gestor-stat-box gestor-stat-pend">
                            <span class="gestor-stat-num">${g.pendentes}</span>
                            <span class="gestor-stat-lbl">Pendentes</span>
                        </div>
                    </div>
                </div>
            `;
        }).join("");
    }

    async function carregarFaltas() {
        if (_abortControllerFaltas) {
            _abortControllerFaltas.abort();
        }
        _abortControllerFaltas = new AbortController();
        const signal = _abortControllerFaltas.signal;

        const btnAtualizar = document.getElementById("btn-atualizar-faltas");
        if (btnAtualizar) {
            btnAtualizar.disabled = true;
            btnAtualizar.classList.add("is-loading");
            btnAtualizar.innerText = "Atualizando...";
        }

        carregarListasAutorizacaoFaltas();

        try {
            if (_isVisaoGlobalFaltas()) {
                const gridGestores = document.getElementById("grid-gestores-global");
                const gridBento = document.getElementById("grid-faltas-bento");
                gridGestores.style.display = "grid";
                gridBento.style.display = "none";
                gridGestores.innerHTML = _skeletonCardsFaltas(6);
                try {
                    const res = await fetch("/api/visao-global/gestores", { signal, cache: "no-store" });
                    const data = await res.json();
                    if (!data.sucesso) {
                        gridGestores.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:#dc2626;">${data.mensagem}</div>`;
                        return;
                    }
                    listaGestoresGlobal = data.gestores || [];
                    if (gestorSelecionadoGlobal) {
                        const atualizado = listaGestoresGlobal.find(x => x.id === gestorSelecionadoGlobal.id);
                        if (atualizado) {
                            selecionarGestorVisaoGlobal(atualizado.id);
                            return;
                        }
                        gestorSelecionadoGlobal = null;
                    }
                    atualizarVisibilidadeFiltrosRoot(false);
                    document.getElementById("banner-gestor-selecionado").style.display = "none";
                    gridBento.style.display = "none";
                    gridGestores.style.display = "grid";
                    renderizarGestoresVisaoGlobal(listaGestoresGlobal);
                } catch (err) {
                    if (err.name !== "AbortError") {
                        gridGestores.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#dc2626;">Erro ao carregar gestores.</div>';
                    }
                }
                return;
            }

            const selectStatus = document.getElementById("filtro-status");
            const status = (selectStatus ? selectStatus.value : "PENDENTE").toUpperCase();
            const grid = document.getElementById("grid-faltas-bento");
            grid.style.display = "grid";
            grid.innerHTML = _skeletonCardsFaltas(6);

            try {
                const res = await fetch(`/api/faltas?status=${encodeURIComponent(status)}`, { signal, cache: "no-store" });
                const data = await res.json();
                if (!data.sucesso) {
                    grid.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:#dc2626;">${data.mensagem}</div>`;
                    return;
                }
                listaFaltasCache = data.faltas || [];
                usuarioProprioId = data.usuario_id || usuarioProprioId;
                if (data.kpis_gestor) {
                    document.getElementById("kpi-pendentes").innerText = data.kpis_gestor.pendentes;
                    document.getElementById("kpi-analisadas").innerText = data.kpis_gestor.analisadas;
                }
                filtrarTabelaFaltas();
            } catch (err) {
                if (err.name !== "AbortError") {
                    grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#dc2626;">Falha ao carregar ocorrências.</div>';
                }
            }
        } finally {
            if (btnAtualizar) {
                btnAtualizar.disabled = false;
                btnAtualizar.classList.remove("is-loading");
                btnAtualizar.innerText = "Atualizar";
            }
        }
    }

    function filtrarTabelaFaltas() {
        if (_isVisaoGlobalFaltas()) {
            if (gestorSelecionadoGlobal) aplicarFiltroNoGestorSelecionado();
            return;
        }
        const t = _normFaltas(document.getElementById("filtro-busca").value || "");
        renderizarBentoFaltas(
            t
                ? listaFaltasCache.filter(f =>
                    _normFaltas(f.colaborador_nome).includes(t) ||
                    _normFaltas(f.cracha).includes(t) ||
                    _normFaltas(f.data_ocorrencia).includes(t) ||
                    _normFaltas(f.cargo || "").includes(t) ||
                    _normFaltas(f.centro_custo).includes(t)
                )
                : listaFaltasCache
        );
    }

    async function abrirModalHistoricoGestor() {
        const targetId = _isVisaoGlobalFaltas() ? gestorSelecionadoGlobal?.id : usuarioProprioId;
        if (!targetId) {
            mostrarToast("Não foi possível identificar o perfil para carregar o histórico.", true);
            return;
        }

        const modal = document.getElementById("modal-historico-gestor");
        const tbody = document.getElementById("tbody-historico-gestor");
        const inp = document.getElementById("filtro-hist-gestor");
        if (inp) inp.value = "";
        document.getElementById("hist-gestor-subtitulo").innerText =
            _isVisaoGlobalFaltas() && gestorSelecionadoGlobal
                ? `${gestorSelecionadoGlobal.nome} (Crachá ${gestorSelecionadoGlobal.cracha})`
                : "Todas as movimentações dos meus Centros de Custo";
        tbody.innerHTML = typeof window.gerarSkeletonLinhasTabelaHtml === "function"
            ? window.gerarSkeletonLinhasTabelaHtml(7, 5)
            : '<tr><td colspan="7" style="text-align:center; color:#64748b;">Carregando movimentações...</td></tr>';
        modal.style.display = "flex";

        try {
            const res = await fetch(`/api/visao-global/gestores/${targetId}/historico`);
            const data = await res.json();
            if (!data.sucesso) {
                tbody.innerHTML = `<tr><td colspan="7" style="text-align:center; color:#dc2626;">${data.mensagem}</td></tr>`;
                return;
            }
            listaHistoricoGestorCache = data.movimentacoes || [];
            renderizarHistoricoGestor(listaHistoricoGestorCache);
        } catch (e) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:#dc2626;">Erro ao carregar histórico.</td></tr>';
        }
    }

    function fecharModalHistoricoGestor() {
        const modal = document.getElementById("modal-historico-gestor");
        if (modal) modal.style.display = "none";
    }

    function filtrarHistoricoGestor() {
        const t = _normFaltas(document.getElementById("filtro-hist-gestor")?.value || "");
        renderizarHistoricoGestor(
            t ? listaHistoricoGestorCache.filter(m =>
                _normFaltas(m.colaborador).includes(t) ||
                _normFaltas(m.setor).includes(t) ||
                _normFaltas(m.tipo_label).includes(t) ||
                _normFaltas(m.detalhe).includes(t) ||
                _normFaltas(m.executado_por || "").includes(t) ||
                _normFaltas(m.data_falta).includes(t)
            ) : listaHistoricoGestorCache
        );
    }

    function renderizarHistoricoGestor(lista) {
        const tbody = document.getElementById("tbody-historico-gestor");
        if (!tbody) return;
        if (!lista.length) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:#64748b;">Nenhuma movimentação registrada.</td></tr>';
            return;
        }
        tbody.innerHTML = lista.map(m => {
            const pillClass = m.tipo === "ANALISE"
                ? "pill-analisada"
                : (m.tipo === "TRANSFERENCIA" ? "pill-utilizado" : (m.tipo === "DEVOLUCAO" ? "pill-pendente" : "pill-expirado"));

            const autorHtml = m.outro_perfil
                ? `<div><strong>${m.executado_por}</strong></div><span class="status-pill pill-pendente" style="margin-top:3px; font-size:0.65rem;">Feito por outro perfil</span>`
                : `<span>${m.executado_por || "--"}</span>`;

            return `
                <tr ${m.outro_perfil ? 'style="background:#fffbeb;"' : ''}>
                    <td>${m.data_hora}</td>
                    <td><span class="status-pill ${pillClass}">${m.tipo_label}</span></td>
                    <td><strong>${m.colaborador}</strong></td>
                    <td>${m.data_falta}</td>
                    <td>${m.setor}</td>
                    <td>${autorHtml}</td>
                    <td>${m.detalhe}</td>
                </tr>
            `;
        }).join("");
    }

    function solicitarDevolucaoCC() {
        if (!ocorrenciaDetalheAtual) return;
        const destinoTxt = ocorrenciaDetalheAtual.cc_origem_nome || "setor de origem";
        abrirModalConfirmacao({
            titulo: "Devolver Centro de Custo",
            mensagem: `Deseja devolver <strong>${ocorrenciaDetalheAtual.colaborador_nome}</strong> para <strong>${destinoTxt}</strong>? Todas as ocorrências e análises vinculadas a este colaborador serão desfeitas e voltarão para Pendente.`,
            textoBotao: "Sim, Devolver CC",
            onConfirm: async () => {
                const res = await fetch(`/api/faltas/${ocorrenciaDetalheAtual.id}/devolver-cc`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" }
                });
                const d = await res.json();
                mostrarToast(d.mensagem, !d.sucesso);
                if (d.sucesso) {
                    fecharModalDetalhesOcorrencia();
                    await carregarFaltas();
                    await carregarMetricasRoot();
                }
            }
        });
    }

    function toggleDesfazerBox(exibir) {
        const box = document.getElementById("det-desfazer-box");
        if (!exibir) {
            box.style.display = "none";
            document.getElementById("input-motivo-desfazer").value = "";
            return;
        }
        box.style.display = "block";
        document.getElementById("input-motivo-desfazer").focus();
    }

    async function confirmarDesfazerAnalise() {
        if (!ocorrenciaDetalheAtual) return;
        const inpMotivo = document.getElementById("input-motivo-desfazer");
        const motivo = inpMotivo.value.trim();
        if (!motivo) {
            marcarErroAnalise(inpMotivo);
            mostrarToast("Informe o motivo para desfazer a análise.", true);
            return;
        }

        const btn = document.getElementById("btn-confirmar-desfazer");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Desfazendo...";

        try {
            const res = await fetch(`/api/faltas/${ocorrenciaDetalheAtual.id}/desfazer-analise`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ motivo })
            });
            const data = await res.json();
            mostrarToast(data.mensagem, !data.sucesso);
            if (data.sucesso) {
                fecharModalDetalhesOcorrencia();
                await carregarFaltas();
                await carregarMetricasRoot();
            }
        } catch (err) {
            mostrarToast("Erro ao desfazer análise.", true);
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Confirmar Desfazer";
        }
    }

    function obterClasseSexo(sexo) {
        const s = (sexo || "").trim().toUpperCase();
        if (s === "M" || s === "MASCULINO") return "avatar-masculino";
        if (s === "F" || s === "FEMININO") return "avatar-feminino";
        return "avatar-neutro";
    }

    function renderSvgBonequinho(sexo, size = 34) {
        const s = (sexo || "").trim().toUpperCase();
        if (s === "F" || s === "FEMININO") {
            return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.35" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5.8" r="3.3" fill="currentColor" fill-opacity="0.18"></circle><path d="M9.6 10.5h4.8l2.2 6.3H7.4l2.2-6.3z" fill="currentColor" fill-opacity="0.14"></path><line x1="10.2" y1="16.8" x2="10.2" y2="21"></line><line x1="13.8" y1="16.8" x2="13.8" y2="21"></line></svg>`;
        }
        return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.35" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5.8" r="3.3" fill="currentColor" fill-opacity="0.18"></circle><path d="M7.5 15.5v-2.2a3.2 3.2 0 0 1 3.2-3.2h2.6a3.2 3.2 0 0 1 3.2 3.2v2.2h-9z" fill="currentColor" fill-opacity="0.14"></path><line x1="10.2" y1="15.5" x2="10.2" y2="21"></line><line x1="13.8" y1="15.5" x2="13.8" y2="21"></line></svg>`;
    }

    function renderIconesLinhaTempo(item) {
        const i1 = item.status === "ANALISADA"
            ? `<span class="tl-icon-badge tl-icon-3" title="Analisada"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg></span>`
            : `<span class="tl-icon-badge tl-icon-2" title="Pendente"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg></span>`;
        const i2 = `<span class="tl-icon-badge tl-icon-1" title="Data: ${item.data_ocorrencia}"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><rect x="3" y="4" width="18" height="18" rx="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg></span>`;
        const i3 = `<span class="tl-icon-badge tl-icon-1" title="Setor: ${item.codigo_cc} - ${item.centro_custo}"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path></svg></span>`;
        return `${i1}${i2}${i3}`;
    }

    function agruparFaltasPorColaborador(lista) {
        const mapa = new Map();
        for (const f of lista) {
            const k = f.colaborador_id || f.cracha;
            if (!mapa.has(k)) {
                mapa.set(k, {
                    colaborador_id: f.colaborador_id,
                    cracha: f.cracha,
                    colaborador_nome: f.colaborador_nome,
                    sexo: f.sexo,
                    cargo: f.cargo,
                    status: f.status,
                    movimentado_cc: Boolean(f.movimentado_cc),
                    movimentado_detalhe: f.movimentado_detalhe || "",
                    ocorrencias: []
                });
            }
            if (f.movimentado_cc) {
                mapa.get(k).movimentado_cc = true;
                mapa.get(k).movimentado_detalhe = f.movimentado_detalhe || mapa.get(k).movimentado_detalhe;
            }
            mapa.get(k).ocorrencias.push(f);
        }
        return Array.from(mapa.values());
    }

    function renderizarBentoFaltas(lista) {
        const grid = document.getElementById("grid-faltas-bento");
        grid.style.display = "grid";
        if (!lista.length) {
            grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:28px;">Nenhuma ocorrência encontrada.</div>';
            return;
        }
        grid.innerHTML = agruparFaltasPorColaborador(lista).map(g => {
            const isPend = g.status === "PENDENTE";
            const badgeMov = g.movimentado_cc
                ? `<span class="bento-movimentado-badge" title="${g.movimentado_detalhe || 'Colaborador movimentado de outro Centro de Custo'}">
                       <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
                       Movimentado de Outro CC
                   </span>`
                : "";
            const entries = g.ocorrencias.map(oc => `<div class="timeline-entry" tabindex="0" role="button" onclick="event.stopPropagation(); abrirModalDetalhesOcorrencia(${oc.id})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();event.stopPropagation();abrirModalDetalhesOcorrencia(${oc.id});}"><span class="timeline-date">${oc.data_ocorrencia}</span><span class="timeline-icons">${renderIconesLinhaTempo(oc)}</span></div>`).join("");
            return `<div class="bento-person-card ${g.movimentado_cc ? "card-movimentado" : ""}" tabindex="0" role="button" onclick="abrirModalDetalhesOcorrencia(${g.ocorrencias[0].id})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();abrirModalDetalhesOcorrencia(${g.ocorrencias[0].id});}">
                ${badgeMov}
                <span class="bento-status-dot ${isPend ? "dot-pendente" : "dot-analisada"}"></span>
                <div class="bento-avatar-circle ${obterClasseSexo(g.sexo)} ${!isPend ? "avatar-analisada" : ""}">${renderSvgBonequinho(g.sexo, 34)}</div>
                <div class="bento-person-name">${g.colaborador_nome}</div>
                <div class="bento-person-role">${g.cargo || "Cargo não informado"}</div>
                <div class="bento-timeline">${entries}</div>
            </div>`;
        }).join("");
    }

    function abrirModalDetalhesOcorrencia(id) {
        const falta = listaFaltasCache.find(i => i.id === id);
        if (!falta) return;
        ocorrenciaDetalheAtual = falta;
        const av = document.getElementById("det-hero-avatar");
        av.className = `detalhe-hero-avatar ${obterClasseSexo(falta.sexo)}`;
        av.innerHTML = renderSvgBonequinho(falta.sexo, 28);
        document.getElementById("det-nome").innerText = falta.colaborador_nome;
        document.getElementById("det-cargo").innerText = falta.cargo || "---";
        document.getElementById("det-cracha").innerText = falta.cracha;
        document.getElementById("det-data").innerText = falta.data_ocorrencia;
        document.getElementById("det-cc").innerText = `${falta.codigo_cc} - ${falta.centro_custo}`;
        const isPend = falta.status === "PENDENTE";
        document.getElementById("det-status-badge").innerHTML = isPend ? '<span class="status-pill pill-pendente">PENDENTE</span>' : '<span class="status-pill pill-analisada">ANALISADA</span>';

        const movBox = document.getElementById("det-movimentado-box");
        if (falta.movimentado_cc) {
            document.getElementById("lbl-det-movimentado").innerText = `⇄ ${falta.movimentado_detalhe || "Movimentado de outro Centro de Custo"}`;
            movBox.style.display = "flex";
        } else {
            movBox.style.display = "none";
        }

        const aud = document.getElementById("det-auditoria-box");
        if (!isPend && falta.analise) {
            const l = [`<strong>Analisado por:</strong> ${falta.analise.avaliador} em ${falta.analise.respondido_em}`];
            if (falta.analise.ausencia_programada) l.push("<strong>Motivo:</strong> Ausência programada");
            else {
                if (falta.analise.autorizador_he_nome) l.push(`<strong>Autorizado por:</strong> ${falta.analise.autorizador_he_nome}`);
                if (falta.analise.cobridor) l.push(`<strong>Coberto por:</strong> ${falta.analise.cobridor}`);
                if (falta.analise.redividiu_equipe && falta.analise.qtd_pacientes) l.push(`<strong>Redimensionamento interno:</strong> ${falta.analise.qtd_pacientes} pac / ${falta.analise.qtd_colaboradores} colab`);
                if (falta.analise.justificativa_nao_redimensionada) l.push(`<strong>Adequação:</strong> ${falta.analise.justificativa_nao_redimensionada}`);
            }
            aud.innerHTML = l.join("<br>");
            aud.style.display = "block";
        } else {
            aud.style.display = "none";
        }

        document.getElementById("det-acoes-bar").style.display = isPend ? "flex" : "none";
        document.getElementById("det-acoes-analisada-bar").style.display = !isPend ? "flex" : "none";
        toggleDesfazerBox(false);
        toggleMoverCCBox(false);

        const btnIniciar = document.getElementById("btn-iniciar-analise-det");
        btnIniciar.onclick = (e) => {
            if (e) {
                e.preventDefault();
                e.stopPropagation();
            }
            const idAlvo = falta.id;
            fecharModalDetalhesOcorrencia();
            abrirModalAnalise(idAlvo);
        };
        document.getElementById("modal-detalhes-ocorrencia").style.display = "flex";
    }

    function fecharModalDetalhesOcorrencia() {
        document.getElementById("modal-detalhes-ocorrencia").style.display = "none";
        toggleMoverCCBox(false);
        toggleDesfazerBox(false);
    }

    async function toggleMoverCCBox(exibir) {
        const box = document.getElementById("det-mover-cc-box");
        if (!exibir) {
            box.style.display = "none";
            return;
        }
        box.style.display = "block";
        document.getElementById("input-busca-cc-destino").value = "";
        const ccs = await garantirCCsCarregados();
        renderizarOpcoesCCDestino(ccs);
    }

    function renderizarOpcoesCCDestino(lista) {
        const atual = ocorrenciaDetalheAtual?.codigo_cc || "";
        document.getElementById("select-cc-destino").innerHTML = '<option value="">Selecione o destino...</option>' + lista.filter(c => c.codigo_cc !== atual).map(c => `<option value="${c.id}">${c.codigo_cc} - ${c.nome}</option>`).join("");
    }

    function filtrarSelectCCDestino() {
        const t = _normFaltas(document.getElementById("input-busca-cc-destino").value || "");
        renderizarOpcoesCCDestino(listaCCsGlobal.filter(c => _normFaltas(c.codigo_cc).includes(t) || _normFaltas(c.nome).includes(t)));
    }

    async function confirmarMoverCentroCusto() {
        if (!ocorrenciaDetalheAtual) return;
        const selDest = document.getElementById("select-cc-destino");
        const novoCcId = parseInt(selDest.value, 10);
        if (!novoCcId) {
            marcarErroAnalise(selDest);
            mostrarToast("Selecione o destino.", true);
            return;
        }
        const btn = document.getElementById("btn-confirmar-mover-cc");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Transferindo...";
        try {
            const res = await fetch(`/api/faltas/${ocorrenciaDetalheAtual.id}/mover-cc`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ centro_custo_id: novoCcId, novo_centro_custo_id: novoCcId })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalDetalhesOcorrencia();
                await carregarFaltas();
                await carregarMetricasRoot();
            }
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Confirmar Transferência";
        }
    }

    async function abrirModalPuxarColaborador() {
        ocorrenciaExternaSelecionada = null;
        document.getElementById("input-busca-externa").value = "";
        document.getElementById("box-destino-puxar").style.display = "none";
        document.getElementById("lista-ocorrencias-externas").innerHTML = '<div style="text-align:center;color:#64748b;padding:18px;">Digite ao menos 2 caracteres.</div>';
        document.getElementById("modal-puxar-colaborador").style.display = "flex";
    }

    function fecharModalPuxarColaborador() {
        document.getElementById("modal-puxar-colaborador").style.display = "none";
    }

    function buscarOcorrenciasExternasDebounced() {
        clearTimeout(timerBuscaExterna);
        const t = document.getElementById("input-busca-externa").value.trim();
        if (t.length < 2) return;
        const listaEl = document.getElementById("lista-ocorrencias-externas");
        listaEl.innerHTML = '<div style="text-align:center;color:#64748b;padding:16px;">Buscando colaboradores...</div>';
        timerBuscaExterna = setTimeout(async () => {
            const res = await fetch(`/api/ocorrencias/buscar-externa?q=${encodeURIComponent(t)}`);
            const data = await res.json();
            const itens = data.ocorrencias || data.faltas || [];
            listaEl.innerHTML = itens.length
                ? itens.map(f => `<div class="detalhe-item" style="cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:10px;" onclick='selecionarOcorrenciaExterna(${JSON.stringify(f)})'><div><strong>${f.cracha} - ${f.colaborador_nome}</strong><br><span style="font-size:0.75rem;color:#64748b;">${f.qtd_faltas} falta(s) (${f.qtd_pendentes} pendente(s), ${f.qtd_analisadas} analisada(s)) • ${f.codigo_cc} - ${f.centro_custo}</span></div><button type="button" class="btn btn-primary btn-sm">Selecionar</button></div>`).join("")
                : '<div style="text-align:center;color:#64748b;padding:16px;">Nenhuma ocorrência encontrada.</div>';
        }, 250);
    }

    async function selecionarOcorrenciaExterna(f) {
        ocorrenciaExternaSelecionada = f;
        document.getElementById("lbl-resumo-puxar").innerHTML = `Trazer <strong>${f.cracha} - ${f.colaborador_nome}</strong> — ${f.qtd_faltas} falta(s) (${f.qtd_analisadas} analisada(s) serão desfeitas e voltarão para Pendente):`;
        document.getElementById("box-destino-puxar").style.display = "block";
        let ccs = [];
        try {
            const r = await fetch("/api/centros-custo/transferencia");
            if (r.ok) {
                const d = await r.json();
                ccs = d.centros_custo || [];
            }
        } catch (e) {}
        if (!ccs.length) ccs = await garantirCCsCarregados();
        document.getElementById("select-meu-cc-destino").innerHTML = ccs.map(c => `<option value="${c.id}">${c.codigo_cc} - ${c.nome}</option>`).join("");
    }

    function cancelarSelecaoPuxar() {
        ocorrenciaExternaSelecionada = null;
        document.getElementById("box-destino-puxar").style.display = "none";
    }

    async function confirmarPuxarColaborador() {
        if (!ocorrenciaExternaSelecionada) return;
        const destinoId = parseInt(document.getElementById("select-meu-cc-destino").value, 10);
        const btn = document.getElementById("btn-confirmar-puxar");
        btn.disabled = true;
        btn.classList.add("is-loading");
        btn.innerText = "Alocando...";
        try {
            const res = await fetch(`/api/faltas/${ocorrenciaExternaSelecionada.id}/mover-cc`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ centro_custo_id: destinoId, novo_centro_custo_id: destinoId })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalPuxarColaborador();
                await carregarFaltas();
                await carregarMetricasRoot();
            }
        } finally {
            btn.disabled = false;
            btn.classList.remove("is-loading");
            btn.innerText = "Trazer para Meu Setor";
        }
    }

    async function abrirModalAnalise(id) {
        const falta = listaFaltasCache.find(i => i.id === id);
        if (!falta) return;

        limparTodosErrosAnalise();
        const formEl = document.getElementById("form-analise-falta");
        if (formEl) formEl.reset();

        document.getElementById("analise-ocorrencia-id").value = falta.id;
        document.getElementById("analise-faltante-id").value = falta.colaborador_id || "";
        document.getElementById("analise-faltante-cc-codigo").value = falta.codigo_cc || "";
        document.getElementById("hidden-autorizador-he-nome").value = "";
        dataOcorrenciaAtual = falta.data_ocorrencia || "";
        faltanteCrachaAtual = falta.cracha || "";
        document.getElementById("modal-subtitulo").innerText = `${falta.colaborador_nome} (${falta.cracha}) • ${falta.data_ocorrencia}`;

        autorizadorHeSelecionadoAtual = "";
        listaCCsRemanejadosFalta = [];
        renderizarListaCCsRemanejadosFalta();
        limparCobridorSelecionado();

        document.getElementById("bloco-pergunta-3a").style.display = "none";
        document.getElementById("box-select-autorizador").style.display = "none";
        document.getElementById("bloco-pergunta-3b").style.display = "none";
        document.getElementById("box-origem-cobertura").style.display = "none";
        document.getElementById("box-adequacao-interno").style.display = "none";
        document.getElementById("box-adequacao-remanejamento").style.display = "none";
        document.getElementById("input-filtro-cc-remanejamento").value = "";

        irStepAnalise(1);

        const modalAnaliseEl = document.getElementById("modal-analise");
        modalAnaliseEl.style.display = "flex";

        carregarListasAutorizacaoFaltas();

        if (listaCCsGlobal.length > 0) {
            renderizarSelectCCRemanejamento(listaCCsGlobal);
        } else {
            garantirCCsCarregados().then(ccs => renderizarSelectCCRemanejamento(ccs));
        }
    }

    function fecharModalAnalise() {
        limparTodosErrosAnalise();
        document.getElementById("modal-analise").style.display = "none";
    }

    function renderizarSelectCCRemanejamento(lista) {
        const atualCodigo = document.getElementById("analise-faltante-cc-codigo")?.value || "";
        const sel = document.getElementById("select-cc-origem-remanejamento");
        if (!sel) return;
        sel.innerHTML = '<option value="">Selecione o Centro de Custo de origem...</option>' +
            lista
                .filter(c => c.codigo_cc !== atualCodigo)
                .map(c => `<option value="${c.id}" data-label="${c.codigo_cc} - ${c.nome}">${c.codigo_cc} - ${c.nome}</option>`)
                .join("");
    }

    function filtrarSelectCCRemanejamento() {
        const termo = _normFaltas(document.getElementById("input-filtro-cc-remanejamento")?.value || "");
        const filtrados = termo
            ? listaCCsGlobal.filter(c => _normFaltas(c.codigo_cc).includes(termo) || _normFaltas(c.nome).includes(termo))
            : listaCCsGlobal;
        renderizarSelectCCRemanejamento(filtrados);
    }

    function adicionarCCRemanejamentoFalta() {
        const qtdInput = document.getElementById("input-qtd-colab-remanejado");
        const selCC = document.getElementById("select-cc-origem-remanejamento");
        const qtd = parseInt(qtdInput?.value || "0", 10);
        const ccId = parseInt(selCC?.value || "0", 10);
        const ccLabel = selCC?.options[selCC.selectedIndex]?.getAttribute("data-label") || "";

        if (qtd < 1) {
            marcarErroAnalise(qtdInput);
            mostrarToast("Informe a quantidade de colaboradores (mínimo 1).", true);
            return;
        }
        if (!ccId || !ccLabel) {
            marcarErroAnalise(selCC);
            mostrarToast("Selecione um Centro de Custo de origem.", true);
            return;
        }

        const existente = listaCCsRemanejadosFalta.find(item => item.cc_id === ccId);
        if (existente) {
            existente.qtd += qtd;
        } else {
            listaCCsRemanejadosFalta.push({
                cc_id: ccId,
                cc_label: ccLabel,
                qtd: qtd
            });
        }

        qtdInput.value = "1";
        selCC.value = "";
        limparErroAnalise(qtdInput);
        limparErroAnalise(selCC);
        renderizarListaCCsRemanejadosFalta();
    }

    function removerCCRemanejamentoFalta(idx) {
        listaCCsRemanejadosFalta.splice(idx, 1);
        renderizarListaCCsRemanejadosFalta();
    }

    function renderizarListaCCsRemanejadosFalta() {
        const wrap = document.getElementById("wrap-lista-ccs-remanejados");
        const listEl = document.getElementById("lista-ccs-remanejados");
        const lblTotal = document.getElementById("lbl-total-colab-remanejados");
        if (!wrap || !listEl) return;

        if (!listaCCsRemanejadosFalta.length) {
            wrap.style.display = "none";
            listEl.innerHTML = "";
            return;
        }

        const totalColab = listaCCsRemanejadosFalta.reduce((acc, item) => acc + item.qtd, 0);
        if (lblTotal) {
            lblTotal.innerText = `Total: ${totalColab} colab.`;
        }

        wrap.style.display = "block";
        listEl.innerHTML = listaCCsRemanejadosFalta.map((item, idx) => `
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px; padding:8px 12px; border-radius:10px; background:#f8fafc; border:1px solid #cbd5e1; max-width:100%; box-sizing:border-box;">
                <div style="font-size:0.82rem; color:#0f172a; min-width:0; word-break:break-word;">
                    <strong>${item.qtd} colab.</strong> • ${item.cc_label}
                </div>
                <button type="button" class="btn btn-danger btn-sm" style="padding:3px 9px; font-size:0.75rem; flex-shrink:0;" onclick="removerCCRemanejamentoFalta(${idx})" title="Excluir Centro de Custo">
                    Excluir
                </button>
            </div>
        `).join("");
    }

    function atualizarBarraProgressoAnalise(step, pctCustom = null, labelCustom = null) {
        const map = { 1: 25, 2: 50, 3: 75, 4: 100 };
        const pct = pctCustom ?? map[step] ?? 25;
        document.getElementById("lbl-progresso-etapa").innerText = labelCustom || `Etapa ${step} de 4`;
        document.getElementById("lbl-progresso-pct").innerText = `${pct}% concluído`;
        document.getElementById("barra-progresso-fill").style.width = `${pct}%`;
    }

    function irStepAnalise(step) {
        limparTodosErrosAnalise();
        [1, 2, 3, 4].forEach(i => document.getElementById(`an-step-pane-${i}`)?.classList.toggle("active", i === step));
        if (step === 1) atualizarAcaoStep1();
        else if (step === 3) atualizarSubpergunta3a();
        else if (step === 4) {
            atualizarDetalhesStep4();
            atualizarBarraProgressoAnalise(4);
        } else {
            atualizarBarraProgressoAnalise(step);
        }
    }

    function atualizarAcaoStep1() {
        const q1 = document.querySelector('input[name="q_programada"]:checked');
        const isSim = q1?.value === "1";
        document.getElementById("btn-analise-step1-next").style.display = isSim ? "none" : "inline-flex";
        document.getElementById("btn-step1-salvar").style.display = isSim ? "inline-flex" : "none";
        atualizarBarraProgressoAnalise(1, isSim ? 100 : 25, isSim ? "Etapa 1 • Pronta para finalizar" : "Etapa 1 de 4");
    }

    function avancarDoStep1() {
        const q1 = document.querySelector('input[name="q_programada"]:checked');
        if (!q1) {
            marcarErroAnalise("grid-q-programada");
            mostrarToast("Selecione Sim ou Não.", true);
            return;
        }
        if (q1.value === "1") {
            salvarAnaliseCompleta();
            return;
        }
        irStepAnalise(2);
    }

    function avancarDoStep2() {
        if (!document.querySelector('input[name="q_comunicada"]:checked')) {
            marcarErroAnalise("grid-q-comunicada");
            mostrarToast("Selecione Sim ou Não.", true);
            return;
        }
        irStepAnalise(3);
    }

    function atualizarSubpergunta3a() {
        const q3 = document.querySelector('input[name="q_aut_he"]:checked');
        const bloco3a = document.getElementById("bloco-pergunta-3a");

        if (q3?.value === "1") {
            bloco3a.style.display = "block";
            aoMudarTipoAutorizador();
        } else {
            bloco3a.style.display = "none";
            autorizadorHeSelecionadoAtual = "";
            document.getElementById("hidden-autorizador-he-nome").value = "";
            limparCobridorSelecionado();
            document.getElementById("btn-step3-next").style.display = "inline-flex";
            document.getElementById("btn-step3-salvar").style.display = "none";
            atualizarBarraProgressoAnalise(3, 75, "Etapa 3 de 4");
        }
    }

    async function aoMudarTipoAutorizador() {
        const tipoAut = document.querySelector('input[name="q_tipo_autorizador"]:checked')?.value || "";
        const boxSelect = document.getElementById("box-select-autorizador");
        const selectEl = document.getElementById("select-autorizador-he");
        const hiddenEl = document.getElementById("hidden-autorizador-he-nome");
        const lblSelect = document.getElementById("lbl-select-autorizador");

        if (!tipoAut) {
            boxSelect.style.display = "none";
            document.getElementById("bloco-pergunta-3b").style.display = "none";
            document.getElementById("btn-step3-next").style.display = "inline-flex";
            document.getElementById("btn-step3-salvar").style.display = "none";
            return;
        }

        if (tipoAut === "COORDENACAO") {
            await carregarListasAutorizacaoFaltas();
        }

        const candidato = (selectEl.value || hiddenEl.value || autorizadorHeSelecionadoAtual).trim();
        const lista = tipoAut === "PLANTAO_ADM" ? LISTA_PLANTAO_ADM : LISTA_COORDENACAO;
        lblSelect.innerText = tipoAut === "PLANTAO_ADM"
            ? "Selecione quem autorizou (Plantão Administrativo) *"
            : "Selecione quem autorizou (GER/COORD/SUP) *";

        selectEl.innerHTML = '<option value="">Selecione...</option>' +
            lista.map(nome => `<option value="${nome}">${nome}</option>`).join("");

        if (candidato && lista.includes(candidato)) {
            selectEl.value = candidato;
            hiddenEl.value = candidato;
            autorizadorHeSelecionadoAtual = candidato;
        } else {
            selectEl.value = "";
            hiddenEl.value = "";
            autorizadorHeSelecionadoAtual = "";
        }

        boxSelect.style.display = "block";
        aoSelecionarAutorizador();
    }

    function aoSelecionarAutorizador() {
        const selectEl = document.getElementById("select-autorizador-he");
        const nomeAut = (selectEl?.value || "").trim();
        autorizadorHeSelecionadoAtual = nomeAut;
        document.getElementById("hidden-autorizador-he-nome").value = nomeAut;
        const bloco3b = document.getElementById("bloco-pergunta-3b");

        if (!nomeAut) {
            bloco3b.style.display = "none";
            document.getElementById("btn-step3-next").style.display = "inline-flex";
            document.getElementById("btn-step3-salvar").style.display = "none";
            return;
        }

        bloco3b.style.display = "block";
        atualizarCampoCobridor3a();
    }

    function atualizarCampoCobridor3a() {
        const q3b = document.querySelector('input[name="q_cons_he"]:checked');
        const isSim = q3b?.value === "1";

        if (!isSim) limparCobridorSelecionado();
        document.getElementById("box-origem-cobertura").style.display = isSim ? "block" : "none";
        document.getElementById("btn-step3-next").style.display = isSim ? "none" : "inline-flex";
        document.getElementById("btn-step3-salvar").style.display = isSim ? "inline-flex" : "none";
        atualizarBarraProgressoAnalise(3, isSim ? 100 : 75, isSim ? "Etapa 3 • Cobertura confirmada" : "Etapa 3 de 4");
    }

    function obterNomeAutorizadorAtivo() {
        const selVal = (document.getElementById("select-autorizador-he")?.value || "").trim();
        const hidVal = (document.getElementById("hidden-autorizador-he-nome")?.value || "").trim();
        return selVal || hidVal || (autorizadorHeSelecionadoAtual || "").trim();
    }

    function avancarDoStep3() {
        const q3 = document.querySelector('input[name="q_aut_he"]:checked');
        if (!q3) {
            marcarErroAnalise("grid-q-aut-he");
            mostrarToast("Selecione Sim ou Não na pergunta 3.", true);
            return;
        }

        if (q3.value === "1") {
            const tipoAut = document.querySelector('input[name="q_tipo_autorizador"]:checked');
            if (!tipoAut) {
                marcarErroAnalise("grid-q-tipo-autorizador");
                mostrarToast("Selecione Plantão Administrativo ou GER/COORD/SUP.", true);
                return;
            }
            const nomeAut = obterNomeAutorizadorAtivo();
            if (!nomeAut) {
                marcarErroAnalise("select-autorizador-he");
                mostrarToast("Selecione o nome de quem autorizou.", true);
                return;
            }
            const q3b = document.querySelector('input[name="q_cons_he"]:checked');
            if (!q3b) {
                marcarErroAnalise("grid-q-cons-he");
                mostrarToast("Informe se conseguiu cobertura para esta ausência.", true);
                return;
            }
            if (q3b.value === "1") {
                salvarAnaliseCompleta();
                return;
            }
        }

        irStepAnalise(4);
    }

    function atualizarDetalhesStep4() {
        const tipoAdeq = document.querySelector('input[name="q_tipo_adequacao"]:checked')?.value || "";
        document.getElementById("box-adequacao-interno").style.display = tipoAdeq === "INTERNO" ? "block" : "none";
        document.getElementById("box-adequacao-remanejamento").style.display = tipoAdeq === "REMANEJAMENTO" ? "block" : "none";
    }

    function buscarCobridorDebounced() {
        clearTimeout(timerBuscaCobridor);
        const t = document.getElementById("input-busca-cobridor").value.trim();
        const box = document.getElementById("lista-resultados-cobridor");
        if (t.length < 2) {
            box.style.display = "none";
            return;
        }
        timerBuscaCobridor = setTimeout(async () => {
            const res = await fetch(`/api/colaboradores/buscar?q=${encodeURIComponent(t)}&data=${encodeURIComponent(dataOcorrenciaAtual)}`);
            const d = await res.json();
            const fId = parseInt(document.getElementById("analise-faltante-id").value || "0", 10);
            const list = (d.colaboradores || []).filter(c => c.id !== fId && c.cracha !== faltanteCrachaAtual);
            box.innerHTML = list.length ? list.map(c => `<div class="autocomplete-item" onclick='selecionarCobridor(${JSON.stringify(c)})'><strong>${c.cracha} - ${c.nome}</strong><span>${c.codigo_cc} - ${c.centro_custo}</span></div>`).join("") : '<div class="autocomplete-item"><span>Nenhum encontrado.</span></div>';
            box.style.display = "block";
        }, 250);
    }

    function selecionarCobridor(c) {
        cobridorSelecionadoObj = c;
        document.getElementById("cobridor-colaborador-id").value = c.id;
        document.getElementById("lbl-cobridor-nome").innerText = `${c.cracha} — ${c.nome}`;
        document.getElementById("lbl-cobridor-cc").innerText = `${c.codigo_cc} - ${c.centro_custo}`;
        const inp = document.getElementById("input-busca-cobridor");
        limparErroAnalise(inp);
        inp.style.display = "none";
        document.getElementById("lista-resultados-cobridor").style.display = "none";
        document.getElementById("card-cobridor-selecionado").style.display = "flex";
    }

    function limparCobridorSelecionado() {
        cobridorSelecionadoObj = null;
        document.getElementById("cobridor-colaborador-id").value = "";
        const inp = document.getElementById("input-busca-cobridor");
        if (inp) {
            inp.value = "";
            inp.style.display = "block";
        }
        document.getElementById("lista-resultados-cobridor").style.display = "none";
        document.getElementById("card-cobridor-selecionado").style.display = "none";
    }

    async function salvarAnaliseCompleta() {
        limparTodosErrosAnalise();
        const q1 = document.querySelector('input[name="q_programada"]:checked');
        if (!q1) {
            irStepAnalise(1);
            marcarErroAnalise("grid-q-programada");
            mostrarToast("Selecione Sim ou Não na pergunta 1.", true);
            return;
        }

        const prog = q1.value === "1";
        const payload = {
            ocorrencia_id: parseInt(document.getElementById("analise-ocorrencia-id").value, 10),
            ausencia_programada: prog
        };

        if (!prog) {
            const q2 = document.querySelector('input[name="q_comunicada"]:checked');
            const q3 = document.querySelector('input[name="q_aut_he"]:checked');
            if (!q2) {
                irStepAnalise(2);
                marcarErroAnalise("grid-q-comunicada");
                mostrarToast("Responda se a falta foi comunicada com 2h de antecedência.", true);
                return;
            }
            if (!q3) {
                irStepAnalise(3);
                marcarErroAnalise("grid-q-aut-he");
                mostrarToast("Responda se foi autorizado horas extras.", true);
                return;
            }

            const autHe = q3.value === "1";
            const tipoAut = autHe ? (document.querySelector('input[name="q_tipo_autorizador"]:checked')?.value || null) : null;
            const autNome = autHe ? obterNomeAutorizadorAtivo() : null;
            const consHe = autHe ? document.querySelector('input[name="q_cons_he"]:checked')?.value === "1" : false;

            if (autHe && !tipoAut) {
                irStepAnalise(3);
                marcarErroAnalise("grid-q-tipo-autorizador");
                mostrarToast("Selecione Plantão Administrativo ou GER/COORD/SUP.", true);
                return;
            }
            if (autHe && !autNome) {
                irStepAnalise(3);
                marcarErroAnalise("select-autorizador-he");
                mostrarToast("Selecione o nome de quem autorizou na Etapa 3.", true);
                return;
            }

            if (autHe && consHe) {
                if (!cobridorSelecionadoObj) {
                    irStepAnalise(3);
                    marcarErroAnalise("input-busca-cobridor");
                    mostrarToast("Selecione quem cobriu a ausência.", true);
                    return;
                }
                Object.assign(payload, {
                    comunicada_2h_antecedencia: q2.value === "1",
                    autorizado_hora_extra: true,
                    tipo_autorizador_he: tipoAut,
                    autorizador_he_nome: autNome,
                    conseguiu_he_cobertura: true,
                    cobridor_colaborador_id: cobridorSelecionadoObj.id
                });
            } else {
                const tipoAdeq = document.querySelector('input[name="q_tipo_adequacao"]:checked')?.value || "";
                if (!tipoAdeq) {
                    marcarErroAnalise("grid-q-tipo-adequacao");
                    mostrarToast("Selecione Redimensionamento interno ou Remanejamento entre setores.", true);
                    return;
                }

                if (tipoAdeq === "INTERNO") {
                    const inpPac = document.getElementById("input-qtd-pacientes");
                    const inpCol = document.getElementById("input-qtd-colaboradores");
                    const qtdP = parseInt(inpPac.value || "0", 10);
                    const qtdC = parseInt(inpCol.value || "0", 10);
                    if (qtdP < 1) {
                        marcarErroAnalise(inpPac);
                        mostrarToast("Informe o número de pacientes.", true);
                        return;
                    }
                    if (qtdC < 1) {
                        marcarErroAnalise(inpCol);
                        mostrarToast("Informe o número de colaboradores.", true);
                        return;
                    }
                    Object.assign(payload, {
                        comunicada_2h_antecedencia: q2.value === "1",
                        autorizado_hora_extra: autHe,
                        tipo_autorizador_he: tipoAut,
                        autorizador_he_nome: autNome,
                        conseguiu_he_cobertura: false,
                        redividiu_equipe: true,
                        qtd_pacientes: qtdP,
                        qtd_colaboradores: qtdC,
                        justificativa_nao_redimensionada: null
                    });
                } else {
                    if (!listaCCsRemanejadosFalta.length) {
                        marcarErroAnalise("select-cc-origem-remanejamento");
                        mostrarToast("Adicione pelo menos um Centro de Custo de origem.", true);
                        return;
                    }

                    const totalColabRem = listaCCsRemanejadosFalta.reduce((acc, item) => acc + item.qtd, 0);
                    const detalhesCCs = listaCCsRemanejadosFalta
                        .map(item => `${item.qtd} colab. de ${item.cc_label}`)
                        .join("; ");

                    Object.assign(payload, {
                        comunicada_2h_antecedencia: q2.value === "1",
                        autorizado_hora_extra: autHe,
                        tipo_autorizador_he: tipoAut,
                        autorizador_he_nome: autNome,
                        conseguiu_he_cobertura: false,
                        redividiu_equipe: false,
                        qtd_pacientes: null,
                        qtd_colaboradores: totalColabRem,
                        cc_origem_remanejamento_id: listaCCsRemanejadosFalta[0].cc_id,
                        remanejamentos_setores: listaCCsRemanejadosFalta,
                        justificativa_nao_redimensionada: `Remanejamento entre setores (${totalColabRem} colab.): ${detalhesCCs}`
                    });
                }
            }
        }

        const botoesSalvar = ["btn-step1-salvar", "btn-step3-salvar", "btn-step4-salvar"]
            .map(id => document.getElementById(id))
            .filter(Boolean);
        botoesSalvar.forEach(b => {
            b.disabled = true;
            b.classList.add("is-loading");
            b.innerText = "Salvando...";
        });

        try {
            const res = await fetch("/api/analisar-falta", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            const d = await res.json();
            if (res.ok && d.sucesso) {
                mostrarToast(d.mensagem);
                fecharModalAnalise();
                await carregarFaltas();
                await carregarMetricasRoot();
            } else {
                mostrarToast(d.mensagem || "Erro ao salvar.", true);
            }
        } catch (err) {
            mostrarToast("Erro ao salvar análise.", true);
        } finally {
            botoesSalvar.forEach(b => {
                b.disabled = false;
                b.classList.remove("is-loading");
                b.innerText = "Salvar e Finalizar";
            });
        }
    }

    document.addEventListener("DOMContentLoaded", () => {
        carregarListasAutorizacaoFaltas();
    });
</script>
```
