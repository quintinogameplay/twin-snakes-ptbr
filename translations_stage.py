import json,pathlib
root=pathlib.Path(__file__).parent
c=json.loads((root/'catalog1.json').read_text())
D=json.loads((root/'translations.json').read_text()) if (root/'translations.json').exists() else {}
def add(group,translations):
 g=next(x for x in c['stage'] if x['group']['stage']==group)
 for i,t in translations.items():D[g['entries'][i]['text']]=t
add('r_cmmn',{
814:'M9\nPistola tranquilizante com\nsilenciador. Segure A para\nmirar e solte para atirar.\nEquipada com mira laser.',
816:'SOCOM\nPistola .45. Segure A para\nmirar e solte para atirar.\n12 tiros por carregador.\nAceita silenciador.',
817:'PSG1\nRifle de precisão. Mire em\nprimeira pessoa e atire com A.\nAproxime com B e afaste\ncom X.',
819:'Nikita\nSegure A para mirar em\nprimeira pessoa e solte para\natirar. Controle o míssil\ncom o direcional.',
820:'Stinger\nMíssil portátil terra-ar.\nMire em primeira pessoa e\natire com A. Alinhe a mira\nno alvo para travá-lo.',
821:'Claymore\nMina antipessoal com sensor\nfrontal. Aperte A para armar.\nRasteje sobre ela para\nrecolhê-la.',
822:'C4\nExplosivo plástico com\ndetonador remoto. Aperte A\npara instalar e B para\ndetonar.',
823:'Granada chaff\nDesativa temporariamente\nos aparelhos eletrônicos.\nSegure A para preparar\ne solte para lançar.',
824:'Granada de atordoamento\nAtordoa os inimigos por\nalguns instantes. Segure A\npara preparar e solte\npara lançar.',
829:'Carregador\nCarregador vazio. Segure A\npara preparar e solte para\nlançar. O tempo que segurar\ndefine a distância.',
830:'Granada de fragmentação\nSegure A para preparar\ne solte para lançar.\nO tempo que segurar\ndefine a distância.',
831:'FAMAS\nFuzil de assalto. 25 tiros\npor carregador. Segure A\npara disparar em rajada.\nAperte Y para travar.',
832:'PSG1-T\nRifle tranquilizante. Mire em\nprimeira pessoa e atire com A.\nAproxime com B e afaste\ncom X.',
834:'Revista\nPublicação para adultos,\ncom fotos de mulheres\ne artigos interessantes.\nAperte A para colocar.',
837:'SOCOM\nPistola .45. Segure A para\nmirar e solte para atirar.\n12 tiros por carregador.\nSilenciador instalado.',
840:'Ração\nRefeição pronta que recupera\na vida. Aperte A para usar.\nSe equipada, é usada sozinha\nquando a vida chega a zero.',
842:'Remédio\nRemédio para resfriado.\nSelecione no inventário\ne aperte A para tomar.',
843:'Atadura\nCurativo absorvente que\nestanca o sangramento.\nSelecione no inventário\ne aperte A para usar.',
844:'Pentazemina\nBenzodiazepínico que\nreduz o tremor das mãos\nao mirar. Selecione no\ninventário e use com A.',
846:'Colete à prova de balas\nFeito de fibras especiais.\nQuando equipado, reduz\npela metade o dano\nrecebido.',
847:'Camuflagem óptica\nAtiva-se quando equipada.\nEngana a visão dos inimigos\ne ajuda você a se esconder.',
848:'Detector de minas\nDetecta minas por reação\nquímica. Quando equipado,\nmostra no radar a posição\ndas minas Claymore.',
850:'Máscara de gás\nReduz o consumo da barra\nde oxigênio em locais\ncom gás venenoso.',
851:'Visor noturno\nAmplifica eletronicamente\na pouca luz disponível,\npermitindo enxergar no escuro.',
852:'Visor térmico\nExibe as fontes de calor.\nPermite enxergar no escuro\ne revela a localização\ndas minas Claymore.',
853:'Binóculos\nModelo militar para\nreconhecimento à distância.\nAproxime com B e afaste\ncom X.',
854:'Câmera digital\nAperte A para fotografar.\nAproxime com B e afaste\ncom X.',
855:'Caixa de papelão 1\nEtiqueta: "Heliporto".\nEquipe para se esconder.',
856:'Cigarros\nViciantes e prejudiciais\nà saúde. A marca\npreferida de Snake.',
857:'Cartão de acesso\nCartão de segurança nível #1.\nAbre portas do nível #1.',
859:'Corda\nCorda longa e resistente,\nfeita de fibras de náilon.',
861:'Caixa de papelão 2\nEtiqueta: "Prédio nuclear".\nEquipe para se esconder.',
862:'Caixa de papelão 3\nEtiqueta: "Campo nevado".\nEquipe para se esconder.',
863:'Ketchup\nMolho à base de tomate.\nAperte A para usar.',
864:'Sensor AP\nDetecta formas de vida.\nVibra quando o inimigo\nse aproxima. Desativa as\noutras vibrações enquanto usado.',
866:"'?'\nObjeto desconhecido.\nCom o menu aberto,\naperte A para lançar.",
868:'Silenciador SOCOM\nReduz o ruído dos disparos.\nEquipe junto da SOCOM\npara instalar. Não pode\nser removido depois.',
871:'Bandana\nA bandana de Solid Snake.\nTem o símbolo {8C01}\n(infinito) bordado.',
872:'Plaquetas de identificação\nNo menu ESPECIAL, acesse\no visualizador de plaquetas\npara conferir as que\nvocê já recolheu.',
873:'Disco MO\nDisco óptico com dados\ndos testes do Metal Gear.',
880:'Lenço\nO lenço de Sniper Wolf.\nAinda tem um leve perfume dela.',
881:'Chave PAL\nDispositivo de ativação ou\ncancelamento de emergência.',
882:'Ração\nCongelada.\nDescongele antes de comer.',
883:'SEM RESPOSTA',885:'Otacon - Salvar',890:'Mestre',891:'Garganta Profunda',892:'Sr. X',893:'Atenção',894:'Arquivo não encontrado.',895:'Tentar novamente',896:'Continuar sem salvar',897:'Continuar sem criar arquivo',898:'Continuar',899:'Formatar cartão de memória',900:'Gerenciar cartão de memória',901:'Sim',902:'Não',
903:'Nenhum cartão de memória nas\nentradas A e B. Insira um cartão\nde memória na entrada A ou B.',
904:'Não há espaço livre no cartão de memória\nda entrada <A or B>. Cada novo arquivo de\nMGS THE TWIN SNAKES requer 1 arquivo\ne 3 blocos. Os arquivos existentes\npodem ser carregados ou sobrescritos.',
905:'Dispositivo incorreto na entrada <A or B>.\nInsira um cartão de memória.',
906:'O cartão de memória da entrada <A or B>\nestá danificado e não pode ser usado.',
907:'O cartão da entrada <A or B> contém\ndados corrompidos e precisa ser\nformatado. Deseja formatar?',
908:'Formatar o cartão de memória da entrada\n<A or B> apagará todos os dados salvos.\nDeseja continuar com a formatação?',
909:'Formatando. Não remova o cartão da\nentrada <A or B> nem desligue o aparelho.',
910:'Falha na formatação. O cartão da entrada\n<A or B> está danificado e não pode ser usado.',
911:'O cartão de memória da entrada <A or B>\nfoi formatado.',912:'Criar novo arquivo de jogo',
913:'Salvando no cartão da entrada <A or B>.\nNão remova o cartão de memória\nnem desligue o aparelho.',914:'Continuar sem criar arquivo.',915:'Jogo salvo.',
916:'Não foi possível salvar o jogo de\nMGS THE TWIN SNAKES no cartão\nde memória da entrada <A or B>.',917:'Carregar arquivo?',
918:'Carregando... Não remova o cartão\nda entrada <A or B> nem desligue o aparelho.',
919:'Falha ao carregar. O arquivo de MGS THE\nTWIN SNAKES no cartão de memória\nda entrada <A or B> está corrompido\ne precisa ser excluído.',920:'Ler diário da missão?',
921:'Esta foto parece estar possuída pelo espírito de um desenvolvedor.',922:'Exorcizar fantasma?',
923:'Acessando. Não remova o cartão da\nentrada <A or B> nem desligue o aparelho.',924:'Carregamento concluído.',925:'Sobrescrever?',
926:'Deseja mesmo remover este arquivo\ndo cartão de memória da entrada <A or B>?',
927:'Apagando arquivo do cartão de memória\nda entrada <A or B>. Não remova\no cartão nem desligue o aparelho.',
928:'O arquivo corrompido foi removido\ndo cartão de memória.',929:'Não foi possível remover o arquivo\ncorrompido do cartão de memória.',930:'Salvar alterações?',931:'Excluir',932:'Continuar sem carregar',933:'SALVAR',934:'NÃO SALVAR',
935:'Nenhum cartão de memória na entrada\n<A or B>. Insira um cartão de memória\nna entrada <A or B>.',
936:'ATENÇÃO: as alterações serão perdidas\nse o cartão da entrada <A or B> for\nremovido durante o álbum de fotos.',
937:'Não foi possível salvar a foto de\nMGS THE TWIN SNAKES no cartão\nde memória da entrada <A or B>.',
938:'Não há espaço livre no cartão de memória\nda entrada <A or B>. Cada nova foto de MGS\nTHE TWIN SNAKES requer 1 arquivo e\n3 blocos. Os arquivos existentes podem\nser carregados ou sobrescritos.',
939:'Falha ao carregar. Não foi possível\ncarregar o arquivo de MGS THE TWIN\nSNAKES da entrada <A or B>.',
940:'Já existe um arquivo com este nome.\nNão foi possível salvar a foto de MGS THE\nTWIN SNAKES no cartão de memória\nda entrada <A or B>.'})
add('n_title',{
0:'Vibração ativada.',1:'Vibração desativada.',2:'Radar padrão. Oculto no modo de infiltração.',3:'Radar desativado.',4:'Radar para iniciantes. Visível também na infiltração.',5:'Ativar/desativar sangue.',6:'Escolha som estéreo / DOLBY® PRO LOGIC® II / mono.',7:'Ativar/desativar legendas.',8:'Escolha o idioma e ative/desative as legendas.',9:'Segure o botão de visão em primeira pessoa para olhar.',10:'Aperte o botão de visão em primeira pessoa para\nentrar nesse modo. Aperte de novo para sair.',11:'CIMA/BAIXO no direcional move a visão\nem primeira pessoa na mesma direção.',12:'CIMA/BAIXO no direcional move a visão\nem primeira pessoa na direção oposta.',13:'Organiza os itens em categorias.',14:'Organiza todos os itens em uma única linha.',15:'Equipar/desequipar a arma ou o item selecionado.',16:'Voltar à arma ou ao item equipado anteriormente.',17:'Ajustar a posição da tela.',18:'Abrir o ajuste de brilho.',19:'Ajuste o brilho do monitor até\na escala cinza abaixo da linha\nazul deixar de aparecer.\nAssim, o brilho ficará ideal\npara este jogo.',20:'O jogo continua se você for descoberto.',21:'O jogo termina se você for descoberto.',22:'ARQUIVO 00\nDescrição da missão',23:'ARQUIVO 01\nResumo da operação',24:'ARQUIVO 02\nEquipe da operação',25:'ARQUIVO 03\nInformações detalhadas',26:'Método de infiltração',27:'Limite de tempo',28:'Responsável pela operação',29:'Equipe de apoio',32:'Dra. Naomi',33:'Reféns',34:'Armas nucleares',35:'Armamento dos terroristas',36:'Exigência dos terroristas',37:'Aprimoramento genético',38:'Forças Especiais de Nova Geração',39:'Motivo da aprovação unânime',40:'Unidade FOXHOUND'})
for n in (1,2):
 g=next(x for x in c['stage'] if x['group']['stage']==f'disk{n}')
 for i in (0,1):D[g['entries'][i]['text']]=f'Troque o disco {2 if i==0 else 1} de MGS THE TWIN SNAKES\npelo disco {1 if i==0 else 2} e feche a tampa.'
 for i in (2,3):D[g['entries'][i]['text']]=f'Insira o disco {i-1} de MGS THE TWIN SNAKES.'
D.pop('',None)
(root/'translations.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n')
print('Traduções:',len(D))
