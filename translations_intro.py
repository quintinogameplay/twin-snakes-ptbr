import json,pathlib
r=pathlib.Path(__file__).parent;c=json.loads((r/'catalog1.json').read_text());D=json.loads((r/'translations.json').read_text())
lines='''A instalação de descarte nuclear{807C}da ilha Shadow Moses,
no arquipélago Fox, Alasca,
foi tomada pelas Forças Especiais{807C}de Nova Geração,
lideradas pela FOXHOUND.
Exigem que o governo entregue{807C}os restos mortais de Big Boss.
Se a exigência não for atendida{807C}em 24 horas,
lançarão uma arma nuclear.
Você tem dois objetivos.
Resgatar Donald Anderson,{807C}chefe da DARPA,
e Kenneth Baker,{807C}presidente da ArmsTech.
Ambos são mantidos como reféns.
Depois, investigar{807C}se os terroristas
têm condições de fazer{807C}um ataque nuclear
e impedi-los, se tiverem.
Como vou entrar?
Vamos nos aproximar de submarino.
E depois?
Lançaremos um veículo subaquático{807C}individual, um SDV.
Quando o SDV chegar ao limite,
abandone-o.
Daí em diante, vá nadando.
A unidade especial FOXHOUND,
sua antiga unidade,{807C}que também comandei.
Então ainda existe...
Seis membros da FOXHOUND{807C}participam desse ato terrorista.
Psycho Mantis,{807C}com seus poderes psíquicos.
Sniper Wolf, a bela e letal{807C}atiradora de elite.
Decoy Octopus, mestre do disfarce.
Vulcan Raven, gigante e xamã.
E Revolver Ocelot,
especialista em interrogatórios{807C}e um pistoleiro formidável.
E, por fim, o comandante...
O líder da FOXHOUND...
Liquid Snake.
Liquid Snake.
A instalação de descarte nuclear{807C}ocupa a ilha inteira.
Eu o orientarei por Codec{807C}quando chegar ao destino.
Alguém vai comigo?
Como sempre, uma missão{807C}solo de infiltração.
Armas e equipamento{807C}adquiridos no local?
Sim.
É uma operação ultrassecreta.
Não espere apoio oficial.
Alerta!
Ele vai passar aqui... Eu sei.
Vou abater umas moscas{807C}que estão me incomodando.
Só isso para carregar?
Para o depósito nuclear, é...
Só isso para carregar?
Campo nevado ao norte das torres...
Só isso para carregar?
Para o heliporto, é...
Só isso para carregar?
Campo nevado ao norte das torres...
Só isso para carregar?
Para o heliporto, é...
Só isso para carregar?
O depósito nuclear, é...


Um Hind D?
Coronel, o que faz um helicóptero{807C}russo aqui?
Não faço ideia...
Parece que a nossa distração{807C}chamou a atenção deles.
É a sua chance de entrar{807C}sem ser visto!
Se quiser entrar,{807C}há a porta da frente.
É o caminho mais rápido,{807C}mas há alto risco de ser visto.
Não posso bater na porta{807C}e pedir para entrar.
E o duto de ar junto à porta?
...Um vigia à esquerda{807C}e outro à direita...
Estão com fuzis calibre 5,56{807C}e granadas...
Deve haver um duto também{807C}no segundo andar.
Não consigo vê-lo daqui.
Deixo a escolha da melhor rota{807C}com você.
Conto com você, Snake.'''.splitlines()
assert len(lines)==75,len(lines)
for e,t in zip(c['demo'][432:507],lines):
 if e['text']:D[e['text']]=t
# First codec block, plus opening-area instructions.
g=c['codec'][0]
for e,t in zip(g['entries'][:3],['Snake! O que está fazendo? Elimine\nos inimigos e saia daí depressa!\n','Use a arma que você encontrou!\n','Pegue a arma que um inimigo deixou!\n']):D[e['text']]=t
g=c['codec'][1]
lines=r'''A frequência dela é 141.52.
Se tiver dúvidas sobre armas ou\nequipamento, pergunte à nossa\nanalista militar, Nastasha.
A frequência dela é 141.52.
Snake, lembre-se: esta é uma operação\nsecreta. Há muitos inimigos e\nvocê está sozinho.
Se for visto, será cercado\nantes que perceba.
Se isso acontecer, estará perdido.
Vá primeiro ao elevador nos fundos\ne suba ao térreo. Depois, procure\no chefe da DARPA.
Snake, no modo normal, ao eliminar\num inimigo sem ser visto, às vezes\nvocê consegue itens dele.
Use o estrangulamento ou a\npistola com silenciador
para eliminar os inimigos\nsem fazer barulho.
Se usar o estrangulamento direito,\npoderá eliminar os inimigos\nsem fazer barulho.
Às vezes, ao sacudir o corpo de\num inimigo caído, ele solta itens.\nTente quando estiver sem munição.
Você ainda não tem uma arma.\nSe entrar em combate, vai ter\nque lutar com as próprias mãos.
Escute, Snake. No combate desarmado,\nsua arma básica é o soco. Aperte\no botão de soco.
Aperte várias vezes para\nderrubar o inimigo com um combo.
Sem uma arma nas mãos, você\npode se aproximar de um soldado\ne arremessá-lo
apertando o botão de arma\nenquanto move o direcional.
Isso pode causar mais dano\nque um simples soco!
Aproxime-se do inimigo sem arma\ne aperte o botão de arma sem\nmover o direcional
para estrangulá-lo.'''.splitlines()
# Literal backslash-n within each translation is converted to a line break.
assert len(lines)==20,len(lines)
for e,t in zip(g['entries'],lines):D[e['text']]=t.replace('\\n','\n')+'\n'
(r/'translations.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n')
print(len(D))
