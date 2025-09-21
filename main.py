def maxmin_select(arr, left, right):
    if left == right:
        return arr[left], arr[left]
    
    if right == left + 1:
        if arr[left] < arr[right]:
            return arr[left], arr[right]
        else:
            return arr[right], arr[left]
    
    mid = (left + right) // 2
    
    min_left, max_left = maxmin_select(arr, left, mid)
    min_right, max_right = maxmin_select(arr, mid + 1, right)
    
    min_global = min(min_left, min_right)
    max_global = max(max_left, max_right)
    
    return min_global, max_global


def maxmin_select_wrapper(arr):
    if not arr:
        raise ValueError("Lista não pode estar vazia")
    
    return maxmin_select(arr, 0, len(arr) - 1)


def main():
    print("Algoritmo MaxMin Select - Divisão e Conquista\n")
    
    print("Exemplo 1: Lista pequena")
    lista1 = [5, 2, 8, 1, 9, 3]
    print(f"Lista: {lista1}")
    menor, maior = maxmin_select_wrapper(lista1)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}")
    print(f"Verificação manual - Min: {min(lista1)}, Max: {max(lista1)}\n")
    
    print("Exemplo 2: Lista com elementos repetidos")
    lista2 = [7, 7, 7, 7, 7]
    print(f"Lista: {lista2}")
    menor, maior = maxmin_select_wrapper(lista2)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}\n")
    
    print("Exemplo 3: Lista ordenada crescente")
    lista3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Lista: {lista3}")
    menor, maior = maxmin_select_wrapper(lista3)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}\n")
    
    print("Exemplo 4: Lista ordenada decrescente")
    lista4 = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    print(f"Lista: {lista4}")
    menor, maior = maxmin_select_wrapper(lista4)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}\n")
    
    print("Exemplo 5: Lista grande")
    import random
    random.seed(42)
    lista5 = [random.randint(1, 1000) for _ in range(20)]
    print(f"Lista (primeiros 10 elementos): {lista5[:10]}...")
    print(f"Tamanho da lista: {len(lista5)}")
    menor, maior = maxmin_select_wrapper(lista5)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}")
    print(f"Verificação manual - Min: {min(lista5)}, Max: {max(lista5)}\n")
    
    print("Exemplo 6: Lista com um único elemento")
    lista6 = [42]
    print(f"Lista: {lista6}")
    menor, maior = maxmin_select_wrapper(lista6)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}\n")
    
    print("Exemplo 7: Lista com dois elementos")
    lista7 = [99, 1]
    print(f"Lista: {lista7}")
    menor, maior = maxmin_select_wrapper(lista7)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}\n")
    
    print("Todos os exemplos executados com sucesso!")


if __name__ == "__main__":
    main()
