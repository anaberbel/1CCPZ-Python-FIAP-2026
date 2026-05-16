temperaturas = [[28, 31, 34, 33],
                [25, 27, 29, 28],
                [32, 35, 36, 34],
                [24, 26, 25, 27]]

media = 0
criticos = 0
maior_risco = 0
auxiliar = 0


for i in range (len(temperaturas)):
    for j in range (len(temperaturas[i])):

        media += temperaturas[i][j] / len(temperaturas[i])

        if temperaturas[i][j] >= 33:
            criticos += 1

        if j == len(temperaturas[i]) - 1:
            print(f"Sala: {(i + 1)}")
            print(f"Média: {media}")
            print(f"Registros Críticos: {criticos}\n")

            if media >= auxiliar:
                auxiliar = media
                maior_risco = i + 1

            media = 0
            criticos = 0


print(f"Sala com maior risco: Sala {maior_risco}")














#soma as medias






