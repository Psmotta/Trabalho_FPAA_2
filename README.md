# MaxMin Select - Algoritmo de Seleção Simultânea

## Descrição do Projeto

Este projeto implementa o algoritmo **MaxMin Select** usando a técnica de **divisão e conquista** para encontrar simultaneamente o maior e o menor elemento de uma lista de inteiros de forma recursiva.

### O que é o algoritmo MaxMin Select?

O MaxMin Select resolve o problema de encontrar o maior e o menor elemento de uma lista em uma única passada, utilizando divisão e conquista. Diferentemente de uma abordagem ingênua que faria `2n - 2` comparações (`n - 1` para encontrar o máximo e `n - 1` para encontrar o mínimo), este algoritmo reduz o número de comparações necessárias.

### Lógica Implementada

O algoritmo funciona da seguinte forma:

1. **Caso Base**  
   - Se há apenas 1 elemento: ele é tanto o mínimo quanto o máximo.  
   - Se há 2 elementos: faz 1 comparação para decidir min e max.

2. **Divisão**  
   - Divide a lista ao meio, criando dois subproblemas.

3. **Conquista**  
   - Resolve recursivamente cada subproblema.

4. **Combinação**  
   - Combina os resultados dos subproblemas:  
     - O mínimo global é o menor entre os mínimos dos subproblemas.  
     - O máximo global é o maior entre os máximos dos subproblemas.

---

## Como Executar

### Pré-requisitos
- Python 3.6 ou superior

### Instruções

1. **Clone ou baixe o projeto**
    
        # Se usando git
        git clone <url-do-repositorio>
        cd maxmin-select

2. **Execute o programa**
    
        python main.py

3. **Saída esperada**  
   O programa executará vários exemplos demonstrando o funcionamento do algoritmo com diferentes tipos de listas (pequenas, grandes, ordenadas, com repetições, etc.).

---

## Exemplos de Saída / Exemplos de Execução

### Resultados dos Testes
    
        Algoritmo MaxMin Select - Divisão e Conquista

        Exemplo 1: Lista pequena
        Lista: [5, 2, 8, 1, 9, 3]
        Menor elemento: 1
        Maior elemento: 9
        Verificação manual - Min: 1, Max: 9

        Exemplo 2: Lista com elementos repetidos
        Lista: [7, 7, 7, 7, 7]
        Menor elemento: 7
        Maior elemento: 7

        Exemplo 3: Lista ordenada crescente
        Lista: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        Menor elemento: 1
        Maior elemento: 10

        Exemplo 4: Lista ordenada decrescente
        Lista: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        Menor elemento: 1
        Maior elemento: 10

        Exemplo 5: Lista grande
        Lista (primeiros 10 elementos): [655, 115, 26, 760, 282, 251, 229, 143, 755, 105]...
        Tamanho da lista: 20
        Menor elemento: 26
        Maior elemento: 914
        Verificação manual - Min: 26, Max: 914

        Exemplo 6: Lista com um único elemento
        Lista: [42]
        Menor elemento: 42
        Maior elemento: 42

        Exemplo 7: Lista com dois elementos
        Lista: [99, 1]
        Menor elemento: 1
        Maior elemento: 99

        Todos os exemplos executados com sucesso!

### Análise dos Resultados

- ✅ **Exemplo 1**: Algoritmo funcionou corretamente (Min: 1, Max: 9)  
- ✅ **Exemplo 2**: Tratou elementos repetidos adequadamente (Min: 7, Max: 7)  
- ✅ **Exemplo 3**: Lista ordenada crescente processada corretamente (Min: 1, Max: 10)  
- ✅ **Exemplo 4**: Lista ordenada decrescente processada corretamente (Min: 1, Max: 10)  
- ✅ **Exemplo 5**: Lista grande (20 elementos) processada com sucesso (Min: 26, Max: 914)  
- ✅ **Exemplo 6**: Caso base de um elemento funcionando (Min: 42, Max: 42)  
- ✅ **Exemplo 7**: Caso base de dois elementos funcionando (Min: 1, Max: 99)

**Verificação manual**: Todos os resultados coincidem com as funções nativas `min()` e `max()` do Python, confirmando a correção do algoritmo.

---

## Explicação do Código (linha a linha)

1. **Função principal (ex.: `maxmin_select(nums)`)**  
   - Valida a entrada (lista não vazia).  
   - Encaminha para a função recursiva com os limites iniciais (ex.: `0` e `len(nums)-1`).

2. **Função recursiva (ex.: `maxmin_rec(nums, left, right)`)**  
   - **Caso base 1 — sublista de 1 elemento**:  
     Retorna `(nums[left], nums[left])` como `(min, max)`.  
   - **Caso base 2 — sublista de 2 elementos**:  
     Faz **1 comparação** entre `nums[left]` e `nums[right]` para decidir `(min, max)`.  
   - **Caso geral (sublista com ≥ 3 elementos)**:  
     2.1 Calcula o meio: `mid = (left + right) // 2`.  
     2.2 Resolve metade esquerda: `(minL, maxL) = maxmin_rec(nums, left, mid)`.  
     2.3 Resolve metade direita: `(minR, maxR) = maxmin_rec(nums, mid + 1, right)`.  
     2.4 **Combinação (2 comparações)**:  
         - `min_global = min(minL, minR)`  ← 1 comparação  
         - `max_global = max(maxL, maxR)`  ← 1 comparação  
     2.5 Retorna `(min_global, max_global)`.

3. **Bloco principal de testes (ex.: `if __name__ == "__main__":`)**  
   - Cria as listas de exemplo (pequena, repetidos, crescente, decrescente, grande, 1 elemento, 2 elementos).  
   - Chama a função principal para cada lista.  
   - Imprime os resultados e, opcionalmente, valida com `min()` e `max()`.

---

## Relatório Técnico (Versão com Resultados Práticos)

### Análise de Complexidade

#### Contagem de Operações (detalhada)

**Modelo de custo.** Contamos **apenas comparações entre elementos da lista**.

**Casos-base**  
- `n = 1`: nenhuma comparação → `C(1) = 0`.  
- `n = 2`: uma única comparação para decidir min/max → `C(2) = 1`.

**Passo recursivo (n ≥ 3)**  
1) Dividimos a lista em duas partes tão equilibradas quanto possível: `n1 = ⌊n/2⌋` e `n2 = ⌈n/2⌉`.  
2) Resolvemos recursivamente cada metade: custos `C(n1)` e `C(n2)`.  
3) **Combinação:** comparamos os mínimos das metades (1 comparação) e os máximos das metades (1 comparação). Total da combinação = **2 comparações**.

Logo, o **número total de comparações** satisfaz a recorrência:
    
        C(n) = C(⌊n/2⌋) + C(⌈n/2⌉) + 2,    com C(1)=0 e C(2)=1.

**Solução fechada para potências de 2**  
Para `n = 2^k` a recorrência fica `C(n) = 2·C(n/2) + 2` (com `C(2)=1`). Resolvendo (por expansão/indução), obtemos:
    
        C(n) = (3/2)·n − 2        (para n = 2^k)

Ex.: `n=4 → C=4`, `n=8 → C=10`, `n=16 → C=22`.

**Cota geral para n qualquer**  
Quando `n` **não** é potência de 2 (metades `⌊n/2⌋` e `⌈n/2⌉`), o valor exato oscila levemente, mas permanece **linear** e muito próximo de `1,5n`. Em particular, vale:
    
        C(n) ≤ ⌈(3/2)·n⌉ − 2 + O(1).

Na prática, o algoritmo fica **no máximo 1 comparação acima** do limite ótimo conhecido (que é `⌈3n/2⌉ − 2`) em alguns `n` não potências de 2, e **atinge o ótimo** para várias entradas (incluindo todas as potências de 2).

> Observação: Existe uma variante “por pares” (varredura iterativa em duplas) que garante exatamente `⌈3n/2⌉ − 2` comparações para todo `n`. Como o trabalho pede **divisão e conquista**, mantivemos a versão recursiva e analisamos sua contagem.

**Tabela ilustrativa (comparações C(n))**

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| C(n) | 0 | 1 | 3 | 4 | 6 | 8 | 9 | 10 | 12 |

Exemplos:  
`n=6`: `C(6)=C(3)+C(3)+2 = 3+3+2 = 8` (ótimo seria 7, diferença de 1).  
`n=8`: `C(8)=2·C(4)+2 = 2·4+2 = 10` (igual ao ótimo `3·8/2 − 2 = 10`).

**Conclusão.** A contagem mostra que `C(n)` cresce linearmente com `n` (constante ~1,5), confirmando a complexidade temporal **Θ(n)**. Isso é coerente com a análise pelo **Teorema Mestre** apresentada abaixo.

#### Teorema Mestre — respostas diretas

Recorrência considerada:
    
        T(n) = 2T(n/2) + O(1)

1) **Parâmetros**  
   - `a = 2`  
   - `b = 2`  
   - `f(n) = O(1)`

2) **log_b(a)**  
   - `log_2(2) = 1`

3) **Caso do Teorema Mestre**  
   - `f(n) = O(n^(1−ε))` com `ε = 1`  ⇒ **Caso 1**

4) **Solução assintótica**  
   - `T(n) = Θ(n)`

#### Validação Prática

Os resultados confirmam que:
1. **Correção:** Todos os exemplos produziram resultados corretos.  
2. **Eficiência:** Algoritmo processou listas de diferentes tamanhos adequadamente.  
3. **Robustez:** Tratou casos especiais (elementos únicos, repetidos, listas ordenadas).

---

## Estrutura de Pastas
    
        maxmin-select/
        ├── main.py              # Implementação do algoritmo MaxMin Select
        ├── README.md            # Documentação do projeto
        └── assets/              # (Futuro) Diagramas e análises visuais
            └── diagrama.png     # (Futuro) Diagrama do algoritmo

## Observações / Versão Final

### Status do Projeto
- ✅ **Implementação:** Algoritmo MaxMin Select implementado e testado  
- ✅ **Validação:** Todos os exemplos executados com sucesso  
- ✅ **Correção:** Resultados verificados contra funções nativas do Python  
- ✅ **Documentação:** README estruturado conforme especificações

### Próximos Passos
- [ ] **Diagrama Visual:** Representação gráfica do algoritmo  
- [ ] **Contagem Detalhada:** Análise precisa do número de comparações  
- [ ] **Análise Empírica:** Medições de performance com diferentes tamanhos  
- [ ] **Comparação:** Benchmark contra outras abordagens

### Observações Importantes
- Esta versão contém os resultados práticos obtidos da execução do algoritmo.  
- Esta versão será expandida com diagrama visual e contagem detalhada de comparações para análise mais precisa da complexidade.