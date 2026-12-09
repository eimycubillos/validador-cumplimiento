"""Valida el cumplimiento de horas por empresa.
Uso:  python src/validar.py [--desde 2025-01-01] [--hasta 2025-03-31] [--umbral-critico 0.7] [--umbral-cumple 0.95]
"""
import argparse, time
from pathlib import Path
import pandas as pd, matplotlib
from openpyxl.styles import PatternFill, Font
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument('--desde', default='2025-01-01'); ap.add_argument('--hasta', default='2025-03-31')
ap.add_argument('--umbral-critico', type=float, default=0.70); ap.add_argument('--umbral-cumple', type=float, default=0.95)
a = ap.parse_args()

t0 = time.time()
maestro = pd.read_csv(R/'data/maestro.csv'); registros = pd.read_csv(R/'data/registros.csv', parse_dates=['fecha'])
registros = registros[(registros.fecha >= a.desde) & (registros.fecha <= a.hasta)]
total = registros.groupby('empresa_id', as_index=False)['horas'].sum()
df = maestro.merge(total, on='empresa_id', how='left').fillna({'horas': 0})
df['cumplimiento'] = df['horas'] / df['horas_meta']
df['estado'] = pd.cut(df['cumplimiento'], [-0.01, a.umbral_critico, a.umbral_cumple, 100], labels=['Crítico','En riesgo','Cumple'])
excepciones = df[df['estado'] != 'Cumple']
resumen = (df.pivot_table(index='regional', columns='estado', values='empresa_id', aggfunc='count', observed=False, fill_value=0)
             .assign(total=lambda x: x.sum(axis=1)))
resumen['% cumple'] = (resumen['Cumple'] / resumen['total']).round(3)

with pd.ExcelWriter(R/'reporte_cumplimiento.xlsx', engine='openpyxl') as w:
    df.to_excel(w, sheet_name='Detalle', index=False)
    excepciones.to_excel(w, sheet_name='Excepciones', index=False)
    resumen.to_excel(w, sheet_name='Resumen por regional')
    for ws in w.book.worksheets:                      # encabezados de colores y columnas legibles
        for cell in ws[1]:
            cell.fill = PatternFill('solid', fgColor='6D28D9'); cell.font = Font(bold=True, color='FFFFFF')
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = max(12, min(40, max(len(str(c.value or '')) for c in col[:50]) + 2))
        ws.freeze_panes = 'A2'

c = df['estado'].value_counts().reindex(['Cumple','En riesgo','Crítico'])
fig, ax = plt.subplots(figsize=(7, 4.2)); fig.patch.set_facecolor('#F5F3FF'); ax.set_facecolor('#F5F3FF')
bars = ax.bar(c.index, c.values, color=['#22C55E','#FACC15','#EF4444'], width=.6)
for b, v in zip(bars, c.values): ax.text(b.get_x() + b.get_width()/2, v + 6, f'{v}  ({v/len(df):.0%})', ha='center', fontweight='bold', color='#1E1B4B')
ax.set_title('Empresas por estado de cumplimiento', loc='left', fontsize=14, fontweight='bold', color='#4C1D95')
ax.set_ylim(0, c.max()*1.18); ax.spines[['top','right','left']].set_visible(False); ax.set_yticks([]); ax.tick_params(axis='x', labelsize=11)
fig.tight_layout(); fig.savefig(R/'docs/estados.png', dpi=140)
dur = time.time() - t0
print(c.to_dict()); print(f'Listo en {dur:.1f} segundos')
