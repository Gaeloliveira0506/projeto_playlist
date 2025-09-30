import streamlit as st 

generos = {
    'Funk' : {
        'mc ig': 'https://youtu.be/PiO9Sc05Wu0?si=KsjaCrcRTeGYnCar',
        'mc kevin' : 'https://youtu.be/M8E9BZp2tKw?si=eKrhKCcvYt2NUW0o',
        'mc rayan sp' : 'https://youtu.be/_N5yvjy_3X8?si=nsmU-HvMM35LWMi6',
        'mc luuk' : 'https://youtu.be/Qn_vY_Awj84?si=YILYetd43TpwSHY3',
    },
    'Trap' : {
        'matue' : 'https://youtu.be/CUFMfGu1yQc?si=dJy4GNVq7o8YKjAt',
        'teto' : 'https://youtu.be/bwpin8Y7yZ0?si=PXRKrOtWDN6cCDKc',
        'alee' : 'https://youtu.be/LC_y6kEJ69g?si=3485p5kLodZ0LLpf',
        'wiu' : 'https://youtu.be/p03BWB5SN4M?si=7YF3iUzfVodBICTS',
    },
    'Sertanejo' : {
        'mateus e kauã' : 'https://youtu.be/BEz8l69aI8Y?si=g6I1Sik2DT2FQCrL',
        'jorge e mateus' : 'https://youtu.be/ICS6uKC93w0?si=0pniHyEsKNUtrBgs',
        'ze neto e cristiano' : 'https://youtu.be/vrnQPxnmFD8?si=vZ8leAk4XOHyysHB',
        'henrique e juliano' : 'https://youtu.be/X8jD3F9PI7Q?si=ZBcmI6Jrjm8LydME',
    },
    'Pagode' : {
        'menos e mais' : 'https://youtu.be/n5wxZ_OBUXk?si=39bgaO-3FYjBh-_0',
        'truma do pagode' : 'https://youtu.be/oZgYN4qfpl4?si=hyTxsFGbR-3GMvHV',
        'pixote' : 'https://youtu.be/QxamVP2dJCA?si=HU425LpVuKvZVTg-',
        'thiaguinho' : 'https://youtu.be/jJX1h7UAllE?si=IDotU2GCUCDrb6Zn',
    }
}

st.sidebar.title('Gael das musicas ')
st.sidebar.image('dj.png')


genero = st.sidebar.selectbox('selecione um genero musical ', generos.keys())

artistas = st.sidebar.selectbox('selecione um artistas', generos[genero].keys())

st.title(artistas)

video, sobre = st.tabs(['video', 'sobre o artista'])

with video:
    st.video(generos[genero][artistas])

with sobre:
    if artistas == 'matue':
        st.markdown('''
                    Matheus Brasileiro Aguiar (Fortaleza, 11 de outubro de 1993), mais conhecido como Matuê, é um rapper, cantor, compositor, guitarrista e empresário brasileiro. Ficou conhecido com o single "Anos Luz", lançado em 2017 e pelo álbum "Máquina do Tempo" lançado em 2020. É considerado um dos símbolos do trap brasileiro.''')
    elif artistas == 'teto':
        st.markdown('''teto é um rapper e cantor baiano, cujo nome verdadeiro é Clériton Sávio Santos Silva, que se destacou no cenário do trap brasileiro por meio de suas prévias musicais virais nas redes sociais, como TikTok e Instagram, antes mesmo do lançamento oficial de suas músicas.''')
    elif artistas == 'alee':
        st.markdown('''Alee é um trapper e compositor baiano, sobrinho de um músico da Timbalada, que começou sua carreira musical no sertanejo, mas migrou para o hip-hop inspirado por artistas como 50 Cent''')
    elif artistas == 'wiu':   
        st.markdown('''é um rapper, compositor e produtor musical nascido em Fortaleza, Ceará, em 2002. Ele é conhecido por misturar estilos musicais, sendo considerado um "último romântico do trap" e lançou o sucesso "Vagabundo de Luxo" em 2024, que inclui a faixa "Rainha da Finesse". ''')
    elif artistas == 'mc ig':
        st.markdown('''MC IG é um funkeiro, compositor e empresário de São Paulo, Brasil, nascido em 12 de maio de 1997, na Zona Norte da cidade. Sua carreira começou em 2015 com o EP "MC IG", mas a fama veio em 2018 com o hit 3 Dias Virado''')
    elif artistas == 'mc kevin':
        st.markdown('''MC Kevin (Kevin Nascimento Bueno) foi um funkeiro brasileiro de São Paulo, conhecido por sucessos como "O Menino Encantou a Quebrada" e "Pra Inveja é Tchau".''')
    elif artistas == 'mc rayan sp':
        st.markdown('''MC Ryan SP, nascido Ryan Santana dos Santos, é um funkeiro paulistano da favela Zaki Narchi, conhecido como o "Tubarão Gigante", que se destacou na cena musical brasileira a partir de 2020 com o hit "Vergonha Pra Mídia"''')
    elif artistas == 'mc luuk':
        st.markdown('''MC Ryan SP, nascido Ryan Santana dos Santos, é um funkeiro paulistano da favela Zaki Narchi, conhecido como o "Tubarão Gigante", que se destacou na cena musical brasileira a partir de 2020 com o hit "Vergonha Pra Mídia"''')
    elif artistas == 'jorge e mateus':
        ('''orge & Mateus é uma dupla brasileira de música sertaneja, formada em Itumbiara em 2005 pelos cantores Jorge Barcelos (vocal) e Mateus Liduário (vocal e guitarra).[1]Precursores do sertanejo universitário, Jorge & Mateus lançaram seu álbum de estreia em 2007, Ao Vivo em Goiânia, produzido por Pinocchio, que alcançou popularidade no país através das canções "Pode Chorar", "De Tanto Te Querer" e "Tem Nada a Ver", o que fez a dupla investir em outros trabalhos ao vivo, que fortaleceram sua notoriedade. Em 2010, foi lançado Aí já Era, primeiro álbum de estúdio da dupla, que marcou o início da parceria com o produtor Dudu Borges, que durou até Os Anjos Cantam em 2015.''')
    elif artistas == 'mateus e kauã':
        ('''Matheus e Kauan são os nomes de uma dupla sertaneja brasileira formada pelos irmãos Matheus Aleixo e Osvaldo (Kauan), que alcançou grande sucesso a partir de 2015 com a música "Que Sorte a Nossa". A dupla é conhecida por sucessos como "A Nossa Praia", "Todo Sol", e por suas diversas apresentações ao vivo, como as do Pátio de Eventos Luiz Lua Gonzaga, onde o cantor Kauan recentemente sofreu uma queda durante um show. ''')
    elif artistas == 'ze neto e cristiano':
        ('''Zé Neto & Cristiano são uma dupla sertaneja brasileira formada em 2011 que se tornou popular com o hit "Seu Polícia" em 2016, emplacando sucessos como "Largado às Traças" e Status que eu não Queria''')
    elif artistas == 'henrique e juliano':
        ('''Henrique & Juliano é uma dupla de sertanejo universitário formada pelos irmãos Ricelly Henrique Tavares Reis (23 de maio de 1989) e Edson Alves dos Reis Junior (27 de novembro de 1990), ambos nascidos na cidade de Palmeirópolis no interior do estado do Tocantins. São os atuais artistas mais populares do Brasil de 2025 de acordo com a lista da Billboard Artistas 25.''')
    elif artistas =='menos e mais':
        ('''Menos É Mais é um grupo brasileiro de pagode formado em 2016 na cidade do Gama no Distrito Federal por Duzão (vocais), Gustavo Goes (percussão), Paulinho Félix (percussão) e Ramon Alvarenga (percussão).[1] O grupo ganhou notoriedade por regravar faixas antigas de sucesso de outros cantores.''')
    elif artistas =='truma do pagode':
        ('''Turma do Pagode é um grupo brasileiro de samba formado em 1994 no bairro de Parada Inglesa, Zona Norte de São Paulo.[2] Ficaram famosos pela sua música que alcançou o primeiro lugar nas paradas de sucesso, "Lancinho". Atualmente, a banda é composta pelos integrantes Leiz, Caramelo, Fabiano Art, Rubinho, Neni Art, Marcelinho TDP, Thiago e Leandro Filé e fazem shows por todo o Brasil.''')
    elif artistas =='pixote':
        ('''Grupo Pixote é um grupo brasileiro de pagode romântico e pop, criado nos anos 90, originário do bairro de Cidade Tiradentes, zona leste de São Paulo, local onde cresceu o vocalista Dodô.[1][2] Inicialmente, o nome do grupo era "Revelação do Pagode",[1][2] mas logo substituíram para Grupo Pixote. É composto, atualmente, por Dodô (vocais), Thiaguinho (teclados) e Tiola Chocolate (tantã).''')
    elif artistas =='thiaguinho':
        ('''Thiago André Barbosa (Presidente Prudente, 11 de março de 1983), mais conhecido pelo seu nome artístico Thiaguinho, é um cantor, compositor, apresentador e empresário brasileiro.Tornou-se conhecido após participar do talent show Fama, em 2002,[2][3] e ganhou notoriedade na música por ter sido integrante do grupo de samba e pagode Exaltasamba, no qual permaneceu de 2003 a 2012.''')