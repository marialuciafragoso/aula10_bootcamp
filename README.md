# aula10_bootcamp
# Aula: Introdução à Programação Orientada a Objetos (POO)

Conceitos fundamentais de POO aplicados em Python, com comparação entre abordagem funcional e orientada a objetos.

---

## Os 4 Pilares da POO

| Pilar | Descrição |
|---|---|
| **Encapsulamento** | Agrupa dados e comportamentos em um único objeto, controlando o acesso interno |
| **Herança** | Permite que uma classe herde atributos e métodos de outra |
| **Polimorfismo** | Um mesmo método pode ter comportamentos diferentes dependendo do objeto |
| **Abstração** | Esconde a complexidade interna, expondo apenas o que é necessário |

---

## Exemplo Prático: Processador de CSV

Para ilustrar a diferença entre as abordagens, foi implementado um processador de CSV que carrega um arquivo, remove células vazias e filtra por estado.

### Abordagem Funcional

A lógica fica concentrada em uma única função que recebe os dados, executa todas as etapas e retorna o resultado. Funciona bem para casos simples, mas tende a crescer em complexidade conforme novas operações são adicionadas.

### Abordagem Orientada a Objetos

A mesma lógica é organizada dentro de uma classe (`ProcessadorCSV`), onde cada responsabilidade vira um método separado. O objeto guarda o estado interno (o arquivo e o DataFrame), e as etapas são orquestradas por um método principal (`processar`).

### Comparação

| | Funcional | Orientada a Objetos |
|---|---|---|
| Organização | Funções isoladas | Dados + comportamentos juntos |
| Reuso | Chama a função diretamente | Instancia objetos reutilizáveis |
| Escalabilidade | Fica complexo com o tempo | Mais fácil de estender |

---

## Tecnologias

- Python 3.x
- pandas
