# 📚 Coleções em Python

As **coleções** são estruturas de dados que armazenam múltiplos valores em uma única variável.

- Cada valor dentro de uma coleção é chamado de **item** (ou **elemento**).
- Esses elementos podem ser:
  - **Homogêneos** → mesmo tipo de dado  
  - **Heterogêneos** → tipos diferentes  

---

## 🔁 Iterabilidade

Toda coleção em Python é **iterável**, ou seja:

> Podemos percorrer seus elementos um a um (ex: usando `for`).

---

## 📦 Tipos de Coleções

Python possui vários tipos de coleções:

- 📋 **Listas (Lists)**
- 🔢 **Tuplas (Tuples)**
- 🧩 **Conjuntos (Sets)**
- 🗂️ **Dicionários (Dictionaries)** → estrutura de **chave/valor**

---

# 📋 Listas

As **listas** são uma das estruturas mais usadas em Python por sua flexibilidade.

## ⭐ Características

- 🔧 **Mutáveis**  
  Podem ser modificadas após a criação:
  - adicionar
  - remover
  - alterar elementos

- 📈 **Expansíveis**  
  Podem crescer dinamicamente e até receber dados de outras listas

- 🔀 **Aceitam múltiplos tipos**  
  Uma lista pode conter diferentes tipos de dados

- 🔢 **Indexadas**  
  Cada elemento possui uma posição (índice), começando do `0`

- ♻️ **Permitem duplicados**  
  Valores repetidos são aceitos

- 🔤 **Ordenáveis**  
  Podem ser ordenadas, **desde que os elementos sejam do mesmo tipo**

---

## 💡 Exemplo

```python
lista = [1, "Python", 3.14, True]

print(lista[0])  # 1