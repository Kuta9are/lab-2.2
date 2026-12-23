import matplotlib.pyplot as plt

P = [
    [0.2, 0.5, 0.2, 0.1],
    [0.4, 0.3, 0.2, 0.1],
    [0.3, 0.3, 0.3, 0.1],
    [0.0, 0.0, 0.0, 1.0],
]

print("Проверка нормировки матрицы переходов:")
for i, row in enumerate(P):
    s = sum(row)
    print(f"  Сумма строки S{i+1} = {s:.4f}  {'OK' if abs(s - 1) < 1e-9 else 'ОШИБКА!'}")

state = [1.0, 0.0, 0.0, 0.0]

history = [state.copy()]
N_STEPS = 10   # <-- было 3, стало 10

for step in range(N_STEPS):
    new_state = [0.0, 0.0, 0.0, 0.0]
    for i in range(4):               # из состояния i
        for j in range(4):           # в состояние j
            new_state[j] += state[i] * P[i][j]
    state = new_state
    history.append(state.copy())


print("\nМатрица переходных вероятностей Pij:")
print("        S1      S2      S3      S4")
for i in range(4):
    print(f"S{i+1}: " + "  ".join(f"{P[i][j]:.4f}" for j in range(4)))

print("\nВероятности состояний после k-го выстрела:")
print(" k     P(S1)     P(S2)     P(S3)     P(S4)")
for k, st in enumerate(history):
    print(f" {k:>2}   " + "  ".join(f"{p:.4f}" for p in st))


ks = list(range(len(history)))
S1 = [history[k][0] for k in ks]
S2 = [history[k][1] for k in ks]
S3 = [history[k][2] for k in ks]
S4 = [history[k][3] for k in ks]

fig, ax = plt.subplots(figsize=(11, 6))

ax.plot(ks, S1, marker='o', linewidth=2, color='red',    label='S1 — целая')
ax.plot(ks, S2, marker='s', linewidth=2, color='blue',   label='S2 — незначительные повреждения')
ax.plot(ks, S3, marker='^', linewidth=2, color='green',  label='S3 — значительные повреждения')
ax.plot(ks, S4, marker='D', linewidth=2, color='orange', label='S4 — уничтожена')

for k in ks:
    for series, color in [(S1, 'red'), (S2, 'blue'),
                          (S3, 'green'), (S4, 'orange')]:

        if k in (0, N_STEPS) or (k < N_STEPS and abs(series[k] - series[k+1]) > 0.03):
            ax.annotate(f"{series[k]:.2f}",
                        (k, series[k]),
                        textcoords="offset points",
                        xytext=(6, 6),
                        fontsize=8,
                        color=color)

ax.set_xlabel("Номер выстрела k", fontsize=12)
ax.set_ylabel("Вероятность P", fontsize=12)
ax.set_title("Изменение вероятностей состояний цели (k = 0..10)", fontsize=13)

ax.set_xticks(ks)
ax.set_xlim(-0.3, N_STEPS + 0.3)
ax.set_ylim(-0.05, 1.05)
ax.grid(True, linestyle='--', alpha=0.6)


ax.legend(
    loc='center left',
    bbox_to_anchor=(1.02, 0.5),
    fontsize=10,
    frameon=True,
)

fig.subplots_adjust(right=0.72)
plt.show()
