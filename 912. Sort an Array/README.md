# LeetCode - Sort an Array


### Descrição do problema
O objetivo do problema é ordenar um array de inteiros de forma eficiente, considerando grandes volumes de dados e restrições de tempo e memória impostas.

### Abordagem inicial
A solução inicial utilizava o algoritmo QuickSort com escolha determinística de pivô.
Embora funcionasse corretamente em alguns casos, essa abordagem apresentou Memory Limit Exceeded (MLE) em entradas específicas, devido ao pior caso do algoritmo.

### Ajuste realizado
Para mitigar o pior caso, foi adotada a escolha aleatória do pivô (randomized quicksort).
Essa técnica reduz a probabilidade de partições desbalanceadas, estabiliza o desempenho médio do algoritmo e permite que a solução passe nos testes da plataforma.

### Aprendizados
Este problema evidenciou como a escolha do pivô no QuickSort pode ser decisiva: uma decisão inadequada pode fazer a solução falhar por limite de memória, enquanto um pequeno ajuste pode torná-la viável.

### Complexidade
- Tempo médio: O(n log n)
- Memória: O(n)