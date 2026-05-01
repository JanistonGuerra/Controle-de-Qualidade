# 🚀 Desafio de Automação Digital: Gestão de Peças, Qualidade e Armazenamento

## 📌 Descrição do Projeto

Este projeto foi desenvolvido como parte da disciplina de **Algoritmos e Lógica de Programação** com o objetivo de simular uma solução de automação industrial.

A aplicação, desenvolvida em Python, substitui o processo manual de inspeção de peças em uma linha de produção, automatizando a validação de qualidade, organização em caixas e geração de relatórios.

---

## 🎯 Objetivo

Automatizar o controle de qualidade de peças industriais, reduzindo erros humanos, aumentando a eficiência e organizando o armazenamento de forma lógica.

---

## ⚙️ Funcionalidades do Sistema

* ✅ Cadastro de peças (peso, cor e comprimento)
* ✅ Validação automática de qualidade
* ✅ Classificação em:

  * Aprovadas
  * Reprovadas (com motivo)
* ✅ Armazenamento automático em caixas (10 peças por caixa)
* ✅ Fechamento automático das caixas
* ✅ Listagem de peças aprovadas e reprovadas
* ✅ Remoção de peças cadastradas
* ✅ Visualização de caixas fechadas
* ✅ Geração de relatório final

---

## 📏 Regras de Negócio

Uma peça será considerada **APROVADA** apenas se atender a TODOS os critérios:

* Peso entre **95g e 105g**
* Cor: **azul** ou **verde**
* Comprimento entre **10cm e 20cm**

Caso contrário, será **REPROVADA**, e o sistema informará o(s) motivo(s).

---

## 🛠️ Tecnologias Utilizadas

* Python 3
* Execução via terminal (CLI)

---

## ▶️ Como Executar o Projeto

### 1. Instalar o Python

Baixe e instale o Python:
https://www.python.org/downloads/

---

### 2. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

---

### 3. Acessar a pasta do projeto

```bash
cd seu-repositorio
```

---

### 4. Executar o programa

```bash
python sistema.py
```

ou (caso necessário):

```bash
python3 sistema.py
```

---

## 🖥️ Menu do Sistema

Ao executar, será exibido:

```
1 - Cadastrar nova peça
2 - Listar peças aprovadas
3 - Listar peças reprovadas
4 - Remover peça
5 - Listar caixas fechadas
6 - Gerar relatório
0 - Sair
```

---

## 🧪 Exemplos de Uso

### ✔ Peça Aprovada

Entrada:

```
Peso: 100
Cor: azul
Comprimento: 15
```

Saída:

```
Peça cadastrada como APROVADA
```

---

### ❌ Peça Reprovada

Entrada:

```
Peso: 120
Cor: vermelho
Comprimento: 25
```

Saída:

```
REPROVADA
Motivo: Peso fora do padrão, Cor inválida, Comprimento fora do padrão
```

---

## 📊 Relatório Final

O sistema gera automaticamente um relatório contendo:

* Total de peças cadastradas
* Quantidade de peças aprovadas
* Quantidade de peças reprovadas
* Motivos das reprovações
* Quantidade de caixas fechadas

---

## 🔮 Possíveis Melhorias Futuras

* Integração com sensores industriais (IoT)
* Leitura automática de dados em tempo real
* Interface gráfica (GUI)
* Integração com banco de dados
* Uso de Inteligência Artificial para análise de qualidade

---

## 👨‍💻 Autor

Projeto desenvolvido por:

**[Seu Nome Aqui]**

---

## 📚 Disciplina

Algoritmos e Lógica de Programação

---

## 📌 Observação

Este projeto tem caráter acadêmico e foi desenvolvido para fins educacionais.
