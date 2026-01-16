# LeetCode — Top K Frequent Elements

### Descrição do problema
O objetivo do problema é retornar os k elementos mais frequentes de um array de inteiros, considerando restrições de tempo e memória.

### Abordagem adotada
A solução utiliza um hash map para contar a frequência de cada elemento presente no array.
Após o mapeamento das frequências, os elementos são ordenados em ordem decrescente com base no número de ocorrências, e os k primeiros são retornados como resultado.

### Análise da solução
A abordagem é direta e de fácil entendimento, permitindo visualizar claramente o processo de contagem e seleção dos elementos mais frequentes.
No entanto, a ordenação é aplicada a todos os elementos distintos, mesmo quando apenas os k mais frequentes são necessários.

### Complexidade
- Tempo: O(n log n)
- Memória: O(n)