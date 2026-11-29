"""Manual review of disc-one dialogue; preserve meaning within GCX slots."""
import json,pathlib,textwrap
r=pathlib.Path(__file__).parent;p=r/'translations.json';d=json.loads(p.read_text())
rows=[
("Then we got a message from Liquid.","Entao Liquid mandou uma mensagem. Disse que, se tentarmos isso de novo, vai lancar a bomba nuclear!"),
('First crouch down by pressing the','Primeiro agache-se com o botao Rastejar. Depois mova o analogico na direcao desejada.'),
("Just remember that you can't move very",'Lembre-se: rastejando, voce se move devagar.'),
('The Genome Soldiers were specially','Os Soldados Genoma foram treinados para entrar em sono leve a qualquer hora e manter a prontidao'),
('You can move safely while','Enquanto cochilam, pode passar em seguranca.'),
('To call the elevator, press the button on','Para chamar o elevador, use o botao Acao no painel ao lado.'),
('Snake, use the elevator to move','Snake, use o elevador para mudar de andar.'),
("Snake, isn't Meryl waiting for you?",'Snake, Meryl esta esperando, nao?'),
("It's rude to keep a lady waiting.",'E rude fazer uma dama esperar.'),
('Select the bomb in the Equipment Window','Selecione a bomba na janela de equipamentos e aperte Confirmar para joga-la.'),
("They're probably being kept somewhere",'Devem estar guardados por perto.'),
('If you kick off the wall while pressing the','Impulsione-se na parede com o analogico para a esquerda ou direita para saltar nessa direcao.'),
('To move a little at a time in a certain','Para se mover aos poucos, mova o analogico segurando o botao B.'),
('Liquid is still hovering around the roof of','Liquid ainda sobrevoa o teto da Torre B. Esta esperando voce...'),
('You could probably use a box too.','Uma caixa tambem deve servir.'),
('Snake, the surveillance camera... When','Snake, cuidado com a camera de vigilancia ao inserir o cartao-chave. Nao deixe que ela o veja.'),
("Snake, we don't need a rattrap. We need",'Snake, nao precisamos de uma ratoeira. Precisamos impedir o lancamento da maldita bomba nuclear!'),
('Snake, is killing rats really that fun?','Snake, matar ratos e tao divertido? Torturar bichos revela uma mente perturbada, sabia?'),
('Press the Action Button to drop down.','Aperte Acao para soltar-se.'),
('Snake, if you want to go up or down a','Snake, para subir ou descer uma escada, aperte Acao perto dela.'),
('Approach the ladder and press the Action','Chegue perto da escada e aperte Acao para subir.'),
("Snake, be careful. You won't be able to",'Cuidado, Snake. Nao podera controlar o missil em areas com interferencia eletronica.'),
('Most people think that we live in a safer','Muitos acham que o mundo esta mais seguro. Mas, com tantas armas nucleares desativadas e residuos por ai,'),
('They are equipped with a thermal homing','Possuem guiagem termica: apos travar a mira, perseguem o alvo automaticamente.'),
('Use your chaff at a long distance to fool','Use chaff de longe para confundir os sistemas eletronicos.'),
("So you're telling me that this base was",'Entao construiram esta base para contornar temporariamente o tratado START-2?'),
('Those terrorists are serious about','Os terroristas falam serio: vao lancar uma arma nuclear.'),
('I am also a military analyst, so I have an','Tambem sou analista militar e conheco bem os sistemas de armas.'),
('you will have to take some lead for that','tera que mirar a frente do alvo para compensar seu movimento.'),
('Are you in the boiler room? Those pipes','Esta na sala da caldeira? Os canos sao antigos e soltam vapor de vez em quando. Cuidado.'),
('You call this "once in a while"?','Chama isso de "vez em quando"?'),
('You got me. But he must be somewhere','Nao sei. Mas ele deve estar mais a frente.'),
('No way!','Nem pensar!'),
]
a=json.loads((r/'translations-disc1-with-local-drafts.json').read_text())
for prefix,target in rows:
 keys=[s for s in a if s.startswith(prefix)]
 if len(keys)!=1:raise ValueError((prefix,len(keys)))
 s=keys[0];d[s]='\n'.join(textwrap.wrap(target,37))+'\n'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print('Reviewed',len(rows),'disc-one dialogue segments')
