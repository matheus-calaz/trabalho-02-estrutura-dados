# Matheus Augusto Muller Calazans - RA 129678

def mediana_de_tres(v: list, ini: int, fim: int) -> int:
    meio = (ini + fim) // 2
    if (v[ini] <= v[meio] <= v[fim]) or (v[fim] <= v[meio] <= v[ini]):
        return meio
    elif (v[meio] <= v[ini] <= v[fim]) or (v[fim] <= v[ini] <= v[meio]):
        return ini
    else:
        return fim


def partition(v: list, ini: int, fim: int) -> int:
    idx_mediana = mediana_de_tres(v, ini, fim)
    v[ini], v[idx_mediana] = v[idx_mediana], v[ini]

    pivo = v[ini]
    j = ini + 1
    for i in range(ini + 1, fim + 1):
        if v[i] < pivo:
            v[i], v[j] = v[j], v[i]
            j += 1
    v[ini], v[j - 1] = v[j - 1], v[ini]
    return j - 1


def quicksort(v: list, ini: int, fim: int) -> None:
    if ini < fim:
        pivo = partition(v, ini, fim)
        quicksort(v, ini, pivo - 1)
        quicksort(v, pivo + 1, fim)


def quick_sort(v: list) -> None:
    n = len(v)
    if n > 1:
        quicksort(v, 0, n - 1)


if __name__ == "__main__":
    vetor = [25, 10, 3, 42, 18, 7, 30, 1]
    print("Vetor original:", vetor)
    quick_sort(vetor)
    print("Vetor ordenado:", vetor)