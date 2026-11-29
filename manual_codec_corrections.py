import json,pathlib,textwrap
R=pathlib.Path(__file__).parent;p=R/'translations.json';d=json.loads(p.read_text())
fix={
"What's the matter, Snake? You out of\nshape from all that dog mushing?\n":'O que houve, Snake? Ficou fora de forma\nconduzindo aqueles trenos?\n',
"Snake, what are you doing? You're\nsupposed to warm it, not cool it. Look for\na warm place.\n":'Snake, precisa aquece-lo, nao esfria-lo.\nProcure um lugar quente.\n',
'¡Snake!\n':'Snake!\n','¿Y Meryl?\n':'E a Meryl?\n','Oh, great.\n':'Ah, otimo.\n','Great job.\n':'Bom trabalho.\n','Last option?\n':'Ultima opcao?\n','on the left.\n':'a esquerda.\n','Ça va Snake ?\n':'Esta bem, Snake?\n',"Che c'è, Snake?\n":'O que foi, Snake?\n','¡Snake, detente!\n':'Snake, pare!\n','No... ¿Gray Fox?\n':'Nao... Gray Fox?\n',"È un'arma stealth!\n":'E uma arma furtiva!\n','¡Yo voy con usted!\n':'Vou com voce!\n','Où vas-tu, Snake ?\n':'Aonde vai, Snake?\n','¡¡Snake, el coronel!!\n':'Snake, o coronel!!\n','Great job. You made it down!\n':'Bom trabalho. Conseguiu descer!\n','¡Snake, ése no es Master Miller!\n':'Snake, esse nao e Master Miller!\n',"L'hai mai sentita? È di Elizabeth Barrett\nBrowning.\n":'Ja ouviu esse poema? E de Elizabeth\nBarrett Browning.\n',
"Sometimes in combat or when you're near\nthe end of your rope,\n":'As vezes, no combate ou quando\nchegamos ao nosso limite,\n',
'Sometimes they are called "flashbangs"\nor "sound and flash grenades."\n':'Tambem sao chamadas de "flashbangs"\nou "granadas de som e luz".\n',
'you can sometimes reach locations\nthat would otherwise be inaccessible.\n':'as vezes e possivel chegar a locais\nque seriam inacessiveis.\n',
'Sometimes you have to sit in position for\ndays, barely moving a muscle.\n':'As vezes e preciso manter a posicao\npor dias, quase sem se mover.\n',
'of various lengths\nand frequency responses. It can confuse\nelectronic equipment.\n':'de comprimentos e respostas de\nfrequencia variados. Isso confunde\nos equipamentos eletronicos.\n',
'Vulcan Raven competes in the World\nEskimo-Indian Olympics in Fairbanks\nevery year.\n':'Vulcan Raven compete todo ano nos\nJogos Mundiais Esquimo-Indigenas\nem Fairbanks.\n',
"Sometimes, even though you know it's a\nlosing battle, you just have to fight or be\ndamned.\n":'As vezes, mesmo sabendo que vai\nperder, e preciso lutar ou aceitar\na condenacao.\n',
'Thermal goggles work by thermal imaging\ninstead of by amplifying light like the\nnight-vision goggles.\n':'O visor termico detecta fontes de\ncalor, em vez de amplificar a luz\ncomo o visor noturno.\n',
'Was ist?\n':'O que foi?\n',
'When you want to use the Codec, push\nSTART and then the A Button.\n':'Para usar o Codec, aperte START\ne depois o botao A.\n',
'When you hear that noise, press\nSTART and then the A Button to\nreceive the call.\n':'Quando ouvir o sinal, aperte START\ne depois o botao A para atender.\n'}
d.update(fix);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print('manual fixes',len(fix))
