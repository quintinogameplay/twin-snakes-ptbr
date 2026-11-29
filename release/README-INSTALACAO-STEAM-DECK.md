# Twin Snakes PT-BR — Steam Deck

Este pacote cria cópias PT-BR dos seus próprios RVZs de `Metal Gear Solid: The Twin Snakes` para usar com Twin Snakes Recomp. Os RVZs originais não são alterados.

## Instalação

1. Instale e abra o Twin Snakes Recomp uma vez no Steam Deck.
2. Extraia este ZIP em uma pasta no Deck.
3. Coloque nessa mesma pasta seus dois RVZs USA, um de cada disco. Os nomes precisam incluir `Disc 1` e `Disc 2`.
4. No modo Desktop, abra o terminal nessa pasta e execute:

   ```bash
   python3 install_ptbr_deck.py
   ```

5. Abra o Twin Snakes Recomp. O Disco 1 inicia a campanha e o Disco 2 será usado na troca normal durante o jogo.

O instalador verifica os arquivos e só cria `Twin Snakes PT-BR (Disc 1).iso` e `Twin Snakes PT-BR (Disc 2).iso` depois da validação. Para recomeçar, apague apenas as cópias PT-BR; nunca é necessário apagar os RVZs originais.
