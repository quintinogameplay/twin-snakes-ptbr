import json,pathlib,textwrap
r=pathlib.Path(__file__).parent;c=json.loads((r/'catalog1.json').read_text());D=json.loads((r/'translations.json').read_text())
lines='''Você pode matar os soldados por estrangulamento se apertar várias vezes o botão de arma.
Solte o botão de arma antes para apenas deixá-los inconscientes.
Snake, na visão em primeira pessoa, aperte o botão de passo à esquerda
ou de passo à direita para se mover lateralmente.
Então posso sair um pouco das sombras para ver o que há à frente?
Sim. Mas lembre-se de que, ao sair das sombras, você fica mais fácil de ser visto.
Se houver perigo, solte o botão e volte depressa para as sombras, certo?
A barra de oxigênio aparece automaticamente quando você está debaixo d'água ou cercado de gás.
Ela representa o ar que resta nos pulmões.
Quando a barra de oxigênio zerar, sua barra de vida começará a diminuir.
Snake, primeiro encontre o chefe da DARPA. Procure pistas.
Snake, não ouviu que levaram o chefe da DARPA para uma cela no primeiro subsolo?
Snake, você não captou o sinal do chefe da DARPA no primeiro subsolo?
Snake, ao entrar num espaço apertado, você muda automaticamente para a visão de infiltração.
Mova o direcional para cima para avançar e para baixo para recuar. Mova para os lados para virar.
Avance sem sair do esconderijo. Observe os inimigos e não deixe que descubram você.
Você também pode disparar na visão de infiltração. Não se esqueça disso.
A visão de infiltração não garante sua segurança. Se o inimigo o vir, é claro que vai atacar.
Cuidado para não ser visto rastejando para o esconderijo.
Mesmo na visão de infiltração, o inimigo pode olhar para dentro do seu esconderijo.
Nesse caso, mova-se para sair do campo de visão dele.
Você não pode descuidar nem na visão de infiltração. Entendeu?
Snake, junto a certas paredes ou obstáculos, você pode olhar por cima do ombro sem se expor.
É a visão de canto. Use-a para achar uma brecha no movimento dos soldados e avançar sem ser visto.
Na visão de canto, use os botões de passo lateral para espiar atrás das esquinas,
e o botão de arma para sair da cobertura e atirar. Isso é muito útil.
Aperte o botão de soco para bater na parede e fazer barulho.
Então posso enganar o inimigo e atraí-lo até mim.
Você é bom em enganar as pessoas, não é?
Só mulheres bonitas como você.
Snake, rastejar é essencial para passar por espaços apertados.
Para se levantar, aperte novamente o botão de rastejar.
Se achar uma caixa de itens, olhe para ela em primeira pessoa. Assim poderá ver o que há dentro.
Ao agarrar um inimigo pelo pescoço, você pode arrastá-lo.
Assim, você pode usá-lo como escudo humano.
É perigoso deixar o corpo de um soldado à vista. Se os companheiros o encontrarem,
ficarão mais atentos.
Ao derrubar um soldado, tente esconder o corpo depressa.
Você pode arrastar o corpo de um inimigo para outro lugar.
Sem nenhuma arma equipada, aproxime-se do corpo e aperte o botão de arma para segurá-lo.
Enquanto mantiver o botão de arma apertado, você pode andar carregando o soldado.
Solte o botão de arma para largar o corpo.
Snake, o inimigo começou uma varredura.
Eles estão vasculhando toda a área atrás de você. Precisa de um bom esconderijo. Tome cuidado.
Os inimigos mantêm contato regular. Se um deles não responder, mandam reforços para investigar.
Se acharem um companheiro inconsciente ou morto, entrarão em alerta máximo.
Esconda o corpo num lugar onde ninguém vá encontrá-lo.
Selecione uma arma e aperte o botão de visão em primeira pessoa.
Agora você pode atacar em primeira pessoa usando o botão de arma.
Na visão em primeira pessoa, pode mirar na cabeça, nos pés e em outros pontos estratégicos.
Você também pode mirar em direções que a visão normal não permite: bem acima, para baixo e outras.
Em primeira pessoa, use os botões de passo para ir aos lados e o de rastejar para se agachar.
Aperte os dois botões de passo lateral ao mesmo tempo para ficar na ponta dos pés.
Isso ajuda a enfrentar o inimigo atrás de uma cobertura. Experimente.
Para mirar com a pistola, segure o botão de arma,
mas, se usar o botão de cancelar arma, pode abaixá-la sem atirar.
O efeito dos dardos tranquilizantes varia muito de acordo com a parte do corpo atingida.
Nas extremidades, como mãos e pés, o efeito demora a aparecer.
Já um tiro na cabeça ou no coração derruba o alvo na hora.
Use a visão em primeira pessoa para mirar com precisão.
Pistolas e armas automáticas causam danos diferentes conforme o local atingido.
Um tiro na mão direita a inutiliza; um tiro na perna impede o alvo de correr.
Um único tiro num ponto vital, como a cabeça ou o coração, derruba o soldado na hora.
Escolha o alvo conforme a situação. Mire em primeira pessoa.
Atire no rádio atrás do quadril direito do inimigo para impedi-lo de chamar reforços.
Use a visão em primeira pessoa para atirar com precisão.
Os reforços inimigos usam proteção no corpo todo. A cabeça é o único alvo viável.
Você terá que atirar em primeira pessoa.
Mesmo que seja visto, há como impedir o inimigo de chamar reforços.
Derrube o soldado antes que avise pelo rádio. Seja rápido para não ter que enfrentar reforços.
Você também pode bloquear o rádio com uma granada chaff.
O inimigo não conseguirá contatar as equipes de reforço.
Destruir o rádio do soldado também é uma boa forma de cortar a comunicação
e impedi-lo de chamar reforços.
Os soldados carregam o rádio atrás do quadril direito.
Mire em primeira pessoa e poderá acertá-lo.
Para render um soldado, aproxime-se sem ser visto e aponte a arma antes que ele possa reagir.
Quando o inimigo levantar as duas mãos, não oferecerá resistência. O que fará depois é com você.
Se sua barra de vida ficar vermelha, seus ferimentos continuarão sangrando.
As manchas de sangue podem revelar sua presença. Cuidado.
Snake, use uma atadura para estancar o sangramento...
Ou fique agachado e descanse um pouco.
Se ficar parado por um tempo, as nanomáquinas do seu corpo produzirão muitas plaquetas,
que ajudam o sangue a coagular e, por fim, estancam o sangramento.
Aperte o botão de rastejar enquanto corre para rolar.
Rolar é uma boa maneira de ir depressa de uma cobertura a outra.
Você também pode rolar contra os soldados para tirá-los do caminho. É um movimento muito útil.
Mova o direcional só um pouco para andar devagar.
Assim, poderá andar em silêncio sobre pisos que normalmente fariam barulho.
Na visão de canto, aperte o botão de passo lateral para espiar atrás da cobertura.'''.splitlines()
assert len(lines)==90,len(lines)
for e,t in zip(c['codec'][1]['entries'][20:110],lines):D[e['text']]=textwrap.fill(t,width=39)+'\n'
(r/'translations.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n');print(len(D))
