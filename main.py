import pandas as pd
from itertools import combinations

# Przykładowy dataframe
# df = pd.DataFrame({
#     'Unique_Column': ['col_A', 'col_B', 'col_C', 'col_D'],
#     'Table_Name': ['tab_a,tab_b', 'tab_a', 'tab_b,tab_c', 'tab_c,tab_d']
# })

# 1. Zamiana stringa z tabelami na zbiory
df['Table_Set'] = df['Table_Name'].apply(lambda x: set(map(str.strip, x.split(','))))
df = df[df['Column_Count'] > 6 ]
# 2. Funkcja do liczenia pokrycia
def table_overlap(set1, set2):
    if not set1 or not set2:
        return 0
    intersection = set1 & set2
    union = set1 | set2
    return len(intersection) / len(union)

# 3. Tworzymy wszystkie kombinacje kolumn (maksymalnie po 6)
groups = []
used_cols = set()

for r in range(2, 7):  # od par do szóstek
    for combo in combinations(df.itertuples(index=False), r):
        columns = [row.Unique_Column for row in combo]
        if any(col in used_cols for col in columns):
            continue  # pomiń jeśli kolumna była już przypisana do grupy

        sets = [row.Table_Set for row in combo]
        total_tables = set().union(*sets)

        # Sprawdzanie pokrycia: każda para w grupie musi mieć >= 50% wspólnych tabel
        valid = True
        for i in range(len(sets)):
            for j in range(i + 1, len(sets)):
                if table_overlap(sets[i], sets[j]) < 0.5:
                    valid = False
                    break
            if not valid:
                break

        if valid:
            groups.append(columns)
            used_cols.update(columns)

# 4. Wyświetlenie grup
for i, group in enumerate(groups, 1):
    print(f"Grupa {i}: {group}")
