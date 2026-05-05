tempos_voltas = []

print("--- Registro de tempos: Stock Car ---")

for i in range(5):
    tempo = float(input(f"Digite o tempo da volta {i+1} (em segundos): "))
    tempos_voltas.append(tempo)

melhor_tempo = min(tempos_voltas)
posicao_melhor = tempos_voltas.index(melhor_tempo) + 1
media_tempo = sum(tempos_voltas) / len(tempos_voltas)

print("\n--- Relatório de Desemprenho ---")
print(f"Melhor volta: {posicao_melhor}ª volta")
print(f"Tempo da melhor volta: {melhor_tempo:.2f}s")
print(f"Média de tempo por volta: {media_tempo:.2f}s")