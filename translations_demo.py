import json,pathlib
root=pathlib.Path(__file__).parent;c=json.loads((root/'catalog1.json').read_text());D=json.loads((root/'translations.json').read_text())
# Each line corresponds to the original English subtitle, preserving its timing.
lines='''Há quanto tempo, Snake.
Eu devia saber que você estava{807C}por trás disso, coronel.
Snake. Direto ao assunto, como sempre.
O que você quer de mim?
Só o convidei para conversarmos.
Convidou!?
É assim que chama mandar{807C}soldados armados atrás de mim?
Desculpe se foram meio brutos.
Mas a situação é muito séria.
Só você pode nos tirar dessa.
Eu saí da FOXHOUND.
Você não é mais meu comandante.{807C}Não recebo ordens suas
nem de ninguém.
Você vai aceitar. Eu sei disso.
Com licença...
Quem é ela?
Dra. Naomi Hunter. Médica da unidade.
Especialista em terapia gênica.
Você é militar?
Não. Civil.
Vim da ATGC.
Prazer em conhecê-lo, Snake.
Relaxe. A injeção não vai doer.
Que injeção é essa?
O que foi? Não gosta de injeção?
Snake, escute.
Há umas cinco horas,
uma ilha no arquipélago Fox,{807C}no Alasca, chamada Shadow Moses,
foi tomada por forças especiais.
Que soldados?
As Forças Especiais de Nova Geração,{807C}lideradas pela FOXHOUND.
Eles fizeram uma exigência{807C}a Washington.
Dizem que, se não for atendida,{807C}lançarão uma arma nuclear.
Uma arma nuclear?
Infelizmente.
A ilha abriga uma instalação secreta{807C}de descarte de armas nucleares.
FOXHOUND com uma arma nuclear!?
Agora entende a gravidade{807C}da situação.
Você tem dois objetivos.
Um:
infiltrar-se na instalação de descarte{807C}nuclear e resgatar os dois reféns.
São Donald Anderson, chefe da DARPA,{807C}e Kenneth Baker,
presidente da ArmsTech.
Dois reféns de peso.
Dois:
investigar se os terroristas{807C}realmente têm condições
de fazer um ataque nuclear
e impedi-los, se tiverem.
Alguma pergunta, Snake?
Pergunta? Nem disse ainda{807C}se vou aceitar a missão.
Você decide depois de saber{807C}mais sobre a situação.
Fale da instalação de descarte{807C}de armas nucleares.
A instalação inclui uma base{807C}subterrânea fortificada.
Nem nossos equipamentos{807C}de inteligência mais avançados
revelam o que acontece lá dentro.
Alguém precisa entrar,{807C}colher informações e nos avisar.
Parece filme de espionagem...
Como vou entrar?
Pelo ar é impossível.
Ainda mais com a tempestade.
Vamos nos aproximar de submarino.
Aproximar?
Sim. A poucos quilômetros.
A instalação tem um sistema{807C}de detecção por sonar.
Ouviriam o motor{807C}ou a nossa hélice.
E depois?
Lançaremos um SDV individual,{807C}um veículo de transporte subaquático.
Lançar?
Como um torpedo.
Mas ele não tem{807C}propulsão própria.
Quando o SDV chegar ao limite,{807C}abandone-o.
Daí em diante, vá nadando.
Quer que eu nade na água{807C}gelada do Alasca?
Não se preocupe.
Esse traje usa os mais novos{807C}avanços da tecnologia politérmica.
A instalação de descarte nuclear{807C}ocupa a ilha inteira.
Eu o orientarei por Codec{807C}quando chegar ao destino.
Alguém vai comigo?
Como sempre, a infiltração{807C}será uma missão solo.
Armas e equipamento{807C}adquiridos no local?
Sim.
É uma operação ultrassecreta.{807C}Não espere apoio oficial.
O chefe da DARPA e o presidente{807C}de uma fabricante de armas...
O que faziam numa instalação{807C}de descarte nuclear?
...A verdade é que havia{807C}exercícios secretos em andamento
quando os terroristas atacaram.
Exercícios muito importantes,{807C}se esses dois estavam envolvidos.
Estavam testando algum tipo{807C}de arma avançada?
Não tenho essa informação.
Sabemos exatamente{807C}onde estão os reféns?'''.splitlines()
assert len(lines)==90,len(lines)
for e,t in zip(c['demo'],lines):D[e['text']]=t
(root/'translations.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n')
print(len(D))
