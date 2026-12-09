import numpy as np, pandas as pd
from faker import Faker
from pathlib import Path
rng = np.random.default_rng(42)
fake = Faker('es_CO'); Faker.seed(42)
OUT = Path(__file__).resolve().parents[1] / "data"
maestro = pd.DataFrame({
    'empresa_id': [f'EMP-{i:04d}' for i in range(600)],
    'razon_social': [fake.company() for _ in range(600)],
    'regional': rng.choice(['Norte','Centro','Sur','Oriente','Occidente'], 600),
    'horas_meta': rng.choice([40, 60, 80, 120], 600),
})
registros = pd.DataFrame({
    'empresa_id': rng.choice(maestro['empresa_id'], 9000),
    'fecha': pd.Timestamp('2025-01-01') + pd.to_timedelta(rng.integers(0, 90, 9000), unit='D'),
    'horas': rng.choice([2, 4, 6, 8], 9000),
})
maestro.to_csv(OUT / 'maestro.csv', index=False)
registros.to_csv(OUT / 'registros.csv', index=False)
print(len(maestro), len(registros))
