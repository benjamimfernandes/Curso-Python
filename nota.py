def processar_bloetim(nota1, nota2, nota3):
    media = (nota1 + nota2 + nota3) / 3

    if media >= 6.0:
        situaçao = "APROVADO"
    else:
        situaçao = "REPROVADO"

    return media, situaçao

media_aluno, status_aluno = processar_bloetim(7.5, 5.0, 8.0)

print (f"Resultado final: Média {media_aluno:.1f} -> status: {status_aluno}")