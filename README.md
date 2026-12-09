# ✅ Validador automático de cumplimiento

## Problema
Validar a mano si cientos de empresas cumplen una meta de horas toma tiempo y genera errores. Hace falta un proceso repetible que muestre rápido quién cumple, quién está en riesgo y quién está en estado crítico.

## Solución
Un script lee el maestro de **600 empresas** y **9.000 registros de horas**, calcula el cumplimiento de cada una y la clasifica: 🔴 Crítico (≤ 70 %), 🟡 En riesgo (≤ 95 %) o 🟢 Cumple. Genera un Excel con tres hojas (**Detalle**, **Excepciones** y **Resumen por regional**) y un gráfico de estados. Los parámetros se pueden cambiar por línea de comandos.

## Herramientas
Python (pandas, matplotlib, openpyxl) · Excel.

## Cómo reproducirlo
```bash
pip install pandas numpy faker openpyxl matplotlib
python src/generar_datos.py
python src/validar.py --desde 2025-01-01 --hasta 2025-03-31 --umbral-critico 0.7 --umbral-cumple 0.95
```

## Resultados
**329 empresas cumplen (55 %), 129 están en riesgo (22 %) y 142 están en estado crítico (24 %).** El script procesa las 600 empresas en aproximadamente 0,2 segundos y entrega el reporte listo en [reporte_cumplimiento.xlsx](reporte_cumplimiento.xlsx).

![estados](docs/estados.png)

## Aprendizajes
Agrupar y cruzar tablas con pandas, parametrizar con `argparse` y entregar un reporte en Excel listo para usar.
