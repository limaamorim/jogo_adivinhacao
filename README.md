
# 🎯 Jogo de Adivinhação com Ranking

Um jogo simples de adivinhação em Python, onde o jogador tenta descobrir um número secreto entre **1 e 20**.  
O jogo armazena os melhores resultados em um **ranking**, permitindo competir com outros jogadores.

---

## 🚀 Funcionalidades

- Sorteio aleatório de um número entre **1 e 20**.
- **Dicas progressivas** para ajudar o jogador (maior/menor, par/ímpar, distância do número secreto).
- **Controle de tentativas** (máximo de 10).
- **Validação de entradas**:
  - Apenas números entre 1 e 20 são aceitos.
  - Impede palpites repetidos.
- **Ranking de melhores jogadores**, salvo em arquivo `ranking.json`.
- **Menu interativo**:
  - Jogar
  - Ver regras
  - Ver ranking
  - Sair

---

## 🛠 Tecnologias Utilizadas

- **Python 3**
- **Biblioteca Padrão do Python**:
  - `random` (para gerar o número secreto)
  - `json` (para salvar e carregar o ranking)
  - `os` (opcional, para limpar tela dependendo do sistema operacional)

---

## 📂 Estrutura do Projeto

```
📦 jogo-adivinhacao
 ┣ 📜 jogo.py           # Código principal do jogo
 ┣ 📜 ranking.json      # Arquivo gerado automaticamente para salvar ranking
 ┗ 📜 README.md         # Documentação do projeto
```

---

## ▶️ Como Executar

1. **Clone este repositório:**
   ```bash
   git clone https://github.com/seu-usuario/jogo-adivinhacao.git
   ```

2. **Acesse a pasta do projeto:**
   ```bash
   cd jogo-adivinhacao
   ```

3. **Execute o jogo:**
   ```bash
   python jogo.py
   ```

---

## 📝 Como Jogar

1. Escolha a opção **Jogar** no menu.
2. Tente adivinhar o número entre **1 e 20**.
3. Caso erre:
   - Receberá **dicas** para ajudar a acertar.
4. Caso acerte:
   - Seu nome e número de tentativas serão salvos no **ranking**.
5. Se não acertar em 10 tentativas, o jogo será encerrado.

---

## 📊 Ranking

O ranking mostra os **5 jogadores com menor número de tentativas**, ordenados automaticamente.  
Os dados são salvos no arquivo `ranking.json` para partidas futuras.

---

## 💡 Exemplo de Execução

```
=== JOGO DA ADIVINHAÇÃO ===
1 - Jogar
2 - Regras
3 - Ranking
4 - Sair

Digite sua opção: 1

Digite seu palpite (1 a 20): 10
Muito baixo! Tente novamente.
Digite seu palpite (1 a 20): 15
Muito alto! Tente novamente.
Digite seu palpite (1 a 20): 12

🎉 PARABÉNS! Você acertou em 3 tentativas!

=== RANKING DOS MELHORES JOGADORES ===
1º - José: 3 tentativas
```

---

## 👨‍💻 Autor

Desenvolvido por **José Fernando**.  
Sinta-se à vontade para contribuir com melhorias!
