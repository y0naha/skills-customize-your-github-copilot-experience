
# 📘 Atividade: Jogo da Forca em Python

## 🎯 Objetivo

Construa um jogo da Forca em Python para praticar manipulação de strings, listas, seleção aleatória, loops, condicionais e entrada de dados do usuário.

## 📝 Tarefas

### 🛠️ Montar uma rodada de jogo

#### Descrição
Prepare uma rodada em que o programa escolhe uma palavra aleatoriamente e mostra ao jogador as letras que ainda precisam ser descobertas.

#### Requisitos
O programa concluído deve:

- Manter uma lista predefinida com pelo menos três palavras.
- Selecionar aleatoriamente uma palavra da lista no início da rodada.
- Mostrar cada letra não descoberta como um sublinhado, separado dos demais (por exemplo, `_ _ _ _` para uma palavra de quatro letras).

### 🛠️ Processar palpites e concluir a partida

#### Descrição
Solicite palpites de letras até o jogador descobrir a palavra ou esgotar as tentativas incorretas disponíveis.

#### Requisitos
O programa concluído deve:

- Solicitar um palpite de uma letra por vez.
- Revelar todas as posições em que a letra aparece e manter visíveis as letras já descobertas.
- Rastrear e exibir quantas tentativas incorretas restam, reduzindo esse número quando o palpite não estiver na palavra.
- Encerrar a partida quando a palavra for descoberta ou não restarem tentativas incorretas.
- Exibir uma mensagem de vitória ou derrota; em caso de derrota, revelar a palavra escolhida.