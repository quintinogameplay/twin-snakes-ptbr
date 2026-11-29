import json
p='translations.json';d=json.load(open(p));replacements={
'Eu devia saber que você estava{807C}por trás disso, coronel.':'Devia saber que era você,{807C}coronel.',
'É assim que chama mandar{807C}soldados armados atrás de mim?':'Chama de convite mandar{807C}soldados atrás de mim?',
'nem de ninguém.':'nem de outros.',
'Quem é ela?':'Quem é?',
'Especialista em terapia gênica.':'Perita em terapia gênica.',
'Parece filme de espionagem...':'Parece filme de espião...',
'Lançaremos um veículo subaquático{807C}individual, um SDV.':'Lançaremos um SDV,{807C}veículo subaquático individual.',
'Lançar?':'Soltar?',
'Não se preocupe.':'Fique calmo.',
'Como sempre, a infiltração{807C}será uma missão solo.':'Como sempre,{807C}uma infiltração solo.',
'...A verdade é que havia{807C}exercícios secretos em andamento':'...Havia exercícios secretos{807C}em andamento',
'no arquipélago Fox, Alasca,':'no arquipélago Fox, Alasca',
'especialista em interrogatórios{807C}e um pistoleiro formidável.':'perito em interrogatórios{807C}e pistoleiro formidável.',
'Como sempre, uma missão{807C}solo de infiltração.':'Como sempre,{807C}uma infiltração solo.',
'É uma operação ultrassecreta.':'Uma operação ultrassecreta.'}
for k,v in d.items():d[k]=replacements.get(v,v)
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
