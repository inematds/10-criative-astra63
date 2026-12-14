"""Gera kit/NN.txt (pedido para copiar) e kit/PEDIDOS.md a partir de prompts/ e prompts/ficha.json."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
F=json.load(open(R+'prompts/ficha.json')); M={d['id']:d for d in json.load(open(R+'medidas.json'))['demos']}
N2={ # segundo pedido: ajuste novo, diferente do que já está no primeiro
'01-corrida':'Facilite a primeira volta para quem nunca jogou: rivais mais lentos, uma seta antes de cada curva e o aviso das teclas na largada. Depois teste a volta inteira.',
'02-massinha':'Varie as piscadas e o bater das nadadeiras, para o movimento não se repetir. Deixe a voz um pouco mais devagar e confira se a legenda acompanha a fala.',
'03-lancamento':None,'07-console':None,
'04-comedia':'Crie mais uma expressão de rosto para cada personagem e troque uma piada falada por uma piada só de imagem. Mantenha a duração.',
'05-site':'Troque os textos, a cor e o endereço pelos da minha empresa. Deixe claro na tela o que ainda é exemplo, como preço e rastreio.',
'06-sala':'Compare o render com a foto e corrija as três diferenças mais visíveis de tamanho ou cor. Depois dê mais dobras ao tecido e mais variação ao veio da madeira.',
'08-egito':'Liste cada construção, roupa e objeto da cena com a época a que pertence e aponte o que não combina. Espere a minha escolha antes de trocar.',
'09-pixel':'Liste cada afirmação do vídeo e diga se vale para todo elevador ou só para alguns. Corrija a fala e a legenda do que não for geral.',
'10-casa':'Corrija os pés que deslizam nas curvas e na escada e a mão que não encosta na maçaneta. Grave de novo o caminho da entrada até a varanda.'}
TROCA={'05-site':('Primeiro, crie com image_gen a imagem referencia.png: a página inicial de um serviço de entregas inventado chamado "Vai Já", com cena 3D isométrica de um galpão branco e laranja, esteira com caixas e uma van branca. Depois recrie essa página em código','Use como referência a imagem da página que eu anexei. Recrie essa página em código'),
'06-sala':('Primeiro, crie com image_gen a imagem referencia.png: foto de arquitetura de uma sala de estar aconchegante com área de jantar ao fundo, madeira, tapete estampado, sofá claro e luminária redonda. Depois recrie esse ambiente no Blender','Use como referência a foto do ambiente que eu anexei. Recrie esse ambiente no Blender')}
EXTRA={'05-site':[('ponha o formulário de coleta acima da cena e deixe os dois campos de endereço visíveis, sem rolagem lateral','ponha o formulário principal, se houver, acima da cena e deixe os campos visíveis, sem rolagem lateral'),('com a cena feita em 3D de verdade e animada: as caixas andam na esteira e a van sai do galpão','com a cena principal feita em 3D de verdade e animada'),('No demo.mp4, comece mostrando a referência ao lado do resultado. ','')],
'06-sala':[('No demo.mp4: a referência ao lado do render no mesmo ângulo e depois um passeio de câmera do sofá até a mesa de jantar.','Entregue um vídeo com a foto ao lado do render no mesmo ângulo e depois um passeio de câmera pelo ambiente.'),('em direção à janela','para dentro do ambiente'),('sem tirar do lugar sofá, tapete e luminária','sem tirar os móveis do lugar')],
'10-casa':[('No demo.mp4: andar','Grave um vídeo curto: andar')],
'03-lancamento':[('"ASTRA 6.3 · feito com um pedido"','"[NOME DO SEU PRODUTO]"')],
'07-console':[('o "INEMA POCKET"','o "[NOME DO SEU APARELHO]"')]}
FIM='''Regras:
- Trabalhe só nesta pasta. Use apenas nomes, marcas e personagens originais ou meus.
- Se faltar um programa, explique qual e peça permissão antes de instalar.
- Antes de dizer que terminou, abra o resultado e olhe. Se for vídeo, extraia alguns quadros e confira um por um. Corrija tela vazia, texto cortado e controle que não responde.
- No fim, diga como eu abro o resultado e o que ficou fraco.'''
o=['# Os 10 pedidos','','Copie o pedido inteiro e cole no Codex, com o GPT-6.3 Astra, numa pasta vazia. Troque o tema e o que estiver entre colchetes pelo seu. Palavras como "vista explodida" e "Cycles" são para a IA: você não precisa conhecê-las.','',
'**Como testamos.** Em 13/12/2026 rodamos os textos da pasta `prompts/` junto com `ferramentas/regras.txt`, que manda gravar o vídeo, conferir os quadros e corrigir. Aqui, as regras que servem para qualquer pessoa já estão no fim de cada pedido. Nos pedidos 5 e 6, a imagem de referência do teste foi criada pela própria IA; nesta versão, você anexa a sua. Esta versão adaptada e os segundos pedidos ainda não passaram por uma rodada nossa.','']
for i,f in enumerate(F,1):
    n=f['id']; t=open(R+f'prompts/{n}.txt').read().strip()
    for a,b in ([TROCA[n]] if n in TROCA else [])+EXTRA.get(n,[]):
        assert a in t,(n,a[:50]); t=t.replace(a,b)
    t=t+'\n\n'+FIM; assert 'demo.mp4' not in t and 'image_gen' not in t,n
    open(R+f'kit/{n}.txt','w').write(t+'\n')
    if N2[n]: f['segundo_pedido']=N2[n]
    if n=='10-casa': f['anexe']='nada, só texto'
    if n=='05-site': f['anexe']='a imagem da página (sua ou autorizada)'
    if n=='07-console': f['como_conferir']='Role de volta: as peças encaixam? No celular, veja se o movimento engasga.'
    m=M[n]; o+=[f"## {i}. {f['titulo']}",'',f"- **Nível de raciocínio:** {'Extra High' if f['esforco']=='xhigh' else 'High'} (escolha ao lado do nome do modelo)",f"- **Anexe:** {f['anexe']}",f"- **Tempo no nosso teste:** {str(m['minutos']).replace('.',',')} min",f"- **Onde usar com cliente:** {f['uso_com_cliente']}",f"- **Como conferir:** {f['como_conferir']}",'','```text',t,'```','',f"**Segundo pedido, para ajustar:** {f['segundo_pedido']}",'']
open(R+'kit/PEDIDOS.md','w').write('\n'.join(o)); json.dump(F,open(R+'prompts/ficha.json','w'),ensure_ascii=False,indent=1)
