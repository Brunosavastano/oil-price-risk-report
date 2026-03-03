"""
Relatório de Risco Global — Preço do Petróleo Brent (Dez 2025 – Mar 2026)
Contexto: Escalada de tensão e guerra EUA–Irã
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
import seaborn as sns
import numpy as np
from datetime import datetime

# ── Configuração visual ─────────────────────────────────────────────
sns.set_theme(style="darkgrid")
plt.rcParams.update({
    'figure.facecolor': '#0a0e17',
    'axes.facecolor': '#111827',
    'axes.edgecolor': '#1e293b',
    'axes.labelcolor': '#94a3b8',
    'text.color': '#e0e6ed',
    'xtick.color': '#64748b',
    'ytick.color': '#64748b',
    'grid.color': '#1e293b',
    'grid.alpha': 0.6,
    'font.family': 'sans-serif',
    'font.sans-serif': ['Segoe UI', 'Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 10,
})

# ── Dados ────────────────────────────────────────────────────────────
raw_data = [
    # Dezembro 2025
    ('2025-12-01', 64.22), ('2025-12-02', 63.37), ('2025-12-03', 63.75),
    ('2025-12-04', 64.15), ('2025-12-05', 64.42), ('2025-12-08', 63.30),
    ('2025-12-09', 62.62), ('2025-12-10', 63.12), ('2025-12-11', 61.87),
    ('2025-12-12', 62.11), ('2025-12-15', 61.55), ('2025-12-16', 59.93),
    ('2025-12-17', 60.61), ('2025-12-18', 60.69), ('2025-12-19', 61.35),
    ('2025-12-22', 62.22), ('2025-12-23', 63.70), ('2025-12-24', 63.70),
    ('2025-12-29', 63.10), ('2025-12-30', 62.30), ('2025-12-31', 61.35),
    # Janeiro 2026 (interpolado — EIA: $62 em 2/Jan → $72.25 em 30/Jan, média $66.60)
    ('2026-01-02', 62.00), ('2026-01-03', 62.30), ('2026-01-06', 62.80),
    ('2026-01-07', 63.20), ('2026-01-08', 63.50), ('2026-01-09', 64.10),
    ('2026-01-10', 64.50), ('2026-01-13', 65.20), ('2026-01-14', 65.80),
    ('2026-01-15', 66.10), ('2026-01-16', 66.50), ('2026-01-17', 66.80),
    ('2026-01-21', 67.50), ('2026-01-22', 68.00), ('2026-01-23', 68.50),
    ('2026-01-24', 69.00), ('2026-01-27', 69.50), ('2026-01-28', 70.20),
    ('2026-01-29', 71.00), ('2026-01-30', 72.25),
    # Fevereiro 2026
    ('2026-02-02', 67.72), ('2026-02-03', 70.01), ('2026-02-04', 71.15),
    ('2026-02-05', 69.87), ('2026-02-06', 70.45), ('2026-02-09', 71.19),
    ('2026-02-10', 71.01), ('2026-02-11', 71.52), ('2026-02-12', 69.80),
    ('2026-02-13', 69.96), ('2026-02-16', 70.81), ('2026-02-17', 69.77),
    ('2026-02-18', 71.78), ('2026-02-19', 73.17), ('2026-02-20', 72.75),
    ('2026-02-23', 71.90), ('2026-02-24', 71.21), ('2026-02-25', 70.69),
    ('2026-02-26', 71.66), ('2026-02-27', 71.32),
    # Março 2026
    ('2026-03-02', 77.24),
]

dates = [datetime.strptime(d, '%Y-%m-%d') for d, _ in raw_data]
prices = [p for _, p in raw_data]

# ── Fases por cor ────────────────────────────────────────────────────
phase_colors = []
for d in dates:
    if d < datetime(2026, 1, 1):
        phase_colors.append('#3b82f6')  # Azul — Fase I
    elif d < datetime(2026, 2, 1):
        phase_colors.append('#f59e0b')  # Âmbar — Fase II
    elif d < datetime(2026, 2, 28):
        phase_colors.append('#a78bfa')  # Roxo — Diplomacia
    else:
        phase_colors.append('#ef4444')  # Vermelho — Guerra

# ── Eventos geopolíticos ────────────────────────────────────────────
events = [
    (datetime(2025, 12, 29), 'Protestos massivos\nno Irã', '#3b82f6', -35, -55),
    (datetime(2026, 1, 9),   'Massacres de\nmanifestantes', '#f59e0b', 20, -60),
    (datetime(2026, 1, 28),  'Trump: "Armada\nrumo ao Irã"', '#f59e0b', -15, 30),
    (datetime(2026, 2, 6),   'Genebra I\n(negociações)', '#a78bfa', 25, -55),
    (datetime(2026, 2, 17),  'Genebra II', '#a78bfa', -30, 30),
    (datetime(2026, 2, 26),  'Negociações\nfracassam', '#a78bfa', -55, -50),
    (datetime(2026, 2, 28),  'ATAQUES\nEUA-ISRAEL', '#ef4444', -60, -65),
]

# ── Figura ───────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(16, 8.5))

# Faixas de fundo por fase
phase_spans = [
    (datetime(2025, 12, 1), datetime(2025, 12, 31), '#3b82f6', 0.04, 'FASE I\nEstabilidade relativa'),
    (datetime(2026, 1, 1),  datetime(2026, 2, 27),  '#f59e0b', 0.04, 'FASE II\nEscalada & diplomacia'),
    (datetime(2026, 2, 28), datetime(2026, 3, 3),   '#ef4444', 0.06, 'FASE III\nGuerra'),
]
for start, end, color, alpha, label in phase_spans:
    ax.axvspan(start, end, color=color, alpha=alpha, zorder=0)
    mid = start + (end - start) / 2
    ax.text(mid, 56.5, label, ha='center', va='bottom', fontsize=8,
            fontweight='bold', color=color, alpha=0.7, zorder=1)

# Linha principal com gradiente por segmentos
for i in range(len(dates) - 1):
    ax.plot(dates[i:i+2], prices[i:i+2],
            color=phase_colors[i], linewidth=2.2, solid_capstyle='round', zorder=3)

# Área preenchida com gradiente
ax.fill_between(dates, prices, 55, alpha=0.08, color='#ef4444', zorder=2)
ax.fill_between(dates[:21], prices[:21], 55, alpha=0.06, color='#3b82f6', zorder=2)
ax.fill_between(dates[21:41], prices[21:41], 55, alpha=0.06, color='#f59e0b', zorder=2)

# Pontos nos extremos
min_idx = prices.index(min(prices))
max_idx = prices.index(max(prices))
ax.scatter([dates[min_idx]], [prices[min_idx]], color='#22c55e', s=80, zorder=5,
           edgecolors='#0a0e17', linewidth=2)
ax.scatter([dates[max_idx]], [prices[max_idx]], color='#ef4444', s=80, zorder=5,
           edgecolors='#0a0e17', linewidth=2)

ax.annotate(f'MIN ${prices[min_idx]:.2f}',
            xy=(dates[min_idx], prices[min_idx]),
            xytext=(15, -25), textcoords='offset points',
            fontsize=9, fontweight='bold', color='#22c55e',
            arrowprops=dict(arrowstyle='->', color='#22c55e', lw=1.2))

ax.annotate(f'$77.24 (+8.3% em 1 dia)',
            xy=(dates[max_idx], prices[max_idx]),
            xytext=(-180, 15), textcoords='offset points',
            fontsize=10, fontweight='bold', color='#ef4444',
            arrowprops=dict(arrowstyle='->', color='#ef4444', lw=1.5),
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#1a0000', edgecolor='#ef4444', alpha=0.9))

# Anotações de eventos
for ev_date, ev_text, ev_color, dx, dy in events:
    # Encontrar preço mais próximo
    closest_idx = min(range(len(dates)), key=lambda i: abs(dates[i] - ev_date))
    ev_price = prices[closest_idx]

    ax.axvline(ev_date, color=ev_color, alpha=0.3, linestyle='--', linewidth=0.8, zorder=2)
    ax.annotate(ev_text, xy=(ev_date, ev_price),
                xytext=(dx, dy), textcoords='offset points',
                fontsize=7.5, fontweight='600', color=ev_color,
                ha='center', va='center',
                arrowprops=dict(arrowstyle='->', color=ev_color, lw=0.8, alpha=0.6),
                bbox=dict(boxstyle='round,pad=0.35', facecolor='#111827',
                          edgecolor=ev_color, alpha=0.9, linewidth=0.8))

# ── Eixos e rótulos ─────────────────────────────────────────────────
ax.set_ylim(55, 82)
ax.set_xlim(datetime(2025, 11, 28), datetime(2026, 3, 5))
ax.set_ylabel('USD por barril', fontsize=11, fontweight='500')

ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0))  # Segundas
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
plt.setp(ax.get_xticklabels(), rotation=40, ha='right', fontsize=9)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:.0f}'))

# Referência $70
ax.axhline(70, color='#475569', linestyle=':', linewidth=0.7, alpha=0.5, zorder=1)
ax.text(datetime(2025, 11, 29), 70.3, '$70 ref', fontsize=7, color='#475569', alpha=0.6)

# ── Título ───────────────────────────────────────────────────────────
fig.text(0.062, 0.96, 'PETRÓLEO BRENT — PREÇO SPOT FOB (USD/bbl)',
         fontsize=16, fontweight='bold', color='#ffffff', ha='left')
fig.text(0.062, 0.935, 'Dezembro 2025 — Março 2026  |  Relatório de Risco Global  |  Contexto: Crise EUA–Irã',
         fontsize=10, color='#64748b', ha='left')

# Barra vermelha lateral (marca visual)
fig.patches.append(mpatches.FancyBboxPatch(
    (0.048, 0.93), 0.006, 0.04, transform=fig.transFigure,
    boxstyle='round,pad=0', facecolor='#ef4444', edgecolor='none', zorder=10))

# ── Legenda customizada ─────────────────────────────────────────────
legend_elements = [
    Line2D([0], [0], color='#3b82f6', lw=2.5, label='Fase I — Estabilidade relativa (Dez)'),
    Line2D([0], [0], color='#f59e0b', lw=2.5, label='Fase II — Escalada & negociações (Jan–Fev)'),
    Line2D([0], [0], color='#a78bfa', lw=2.5, label='Diplomacia em Genebra (Fev)'),
    Line2D([0], [0], color='#ef4444', lw=2.5, label='Fase III — Guerra (28 Fev+)'),
]
leg = ax.legend(handles=legend_elements, loc='upper left', fontsize=8.5,
                frameon=True, fancybox=True, framealpha=0.9,
                edgecolor='#1e293b', facecolor='#111827')
for text in leg.get_texts():
    text.set_color('#94a3b8')

# ── KPIs no canto superior direito ──────────────────────────────────
kpi_text = (
    'Variação Dez→Mar:  +20.3%\n'
    'Spike pós-ataques:  +8.3% (1 dia)\n'
    'Mínima:  $59.93  (16 Dez)\n'
    'Máxima:  $77.24  (02 Mar)'
)
props = dict(boxstyle='round,pad=0.6', facecolor='#1a2332', edgecolor='#1e293b', alpha=0.95)
ax.text(0.98, 0.98, kpi_text, transform=ax.transAxes, fontsize=8.5,
        verticalalignment='top', horizontalalignment='right',
        bbox=props, fontfamily='monospace', color='#cbd5e1', linespacing=1.6)

# ── Rodapé ───────────────────────────────────────────────────────────
fig.text(0.062, 0.01,
         'Fontes: countryeconomy.com · EIA · FRED  |  Jan interpolado (EIA avg $66.60/bbl)  |  '
         'Não constitui aconselhamento financeiro',
         fontsize=7.5, color='#334155', ha='left')

plt.tight_layout(rect=[0.02, 0.03, 0.99, 0.92])
plt.savefig('oil_price_chart.png', dpi=200, bbox_inches='tight',
            facecolor='#0a0e17', edgecolor='none')
plt.savefig('oil_price_chart.pdf', bbox_inches='tight',
            facecolor='#0a0e17', edgecolor='none')
print('Gráficos salvos: oil_price_chart.png e oil_price_chart.pdf')
