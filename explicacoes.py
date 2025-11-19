# explicacoes.py (versão completa expandida com gatilhos)
explicacoes = {

    # PYTHON
    "python": {
        "descricao": "🐍 Python — linguagem fácil de aprender, usada em scripts, web, ciência de dados e IA.",
        "gatilhos": ["python", "pythn", "py", "pytho", "python 🐍", "py💻", "pythõn", "linguagem py", "py code", "py dev", "py script"],
        "niveis": {
            "simples": "Python é uma linguagem que transforma ideias em programas. É fácil de escrever e ler.",
            "media": "Python tem sintaxe clara; você cria scripts, sites com Flask/Django e usa bibliotecas para dados (Pandas) e IA (PyTorch).",
            "completa": "Python é interpretada, multiparadigma, com ecossistema rico (PyPI). Suporta OOP, funções, geradores, decorators e async.",
            "avancada": "Ambientes: virtualenv/venv. Performance: profiling, C extensions (Cython), paralelismo (multiprocessing) vs concorrência (asyncio)."
        }
    },

    # HTML
    "html": {
        "descricao": "🌐 HTML — estrutura das páginas da Web.",
        "gatilhos": ["html", "htm", "htm l", "linguagem html", "htm̃l", "html5", "h t m l"],
        "niveis": {
            "simples": "HTML organiza texto e imagens na página com tags como <p>, <h1> e <img>.",
            "media": "HTML5 trouxe semantic tags (<header>, <nav>, <main>, <section>), formulários e APIs (video, canvas).",
            "avancada": "Use atributos ARIA para acessibilidade e meta tags para SEO."
        }
    },

    # CSS
    "css": {
        "descricao": "🎨 CSS — estilo e layout das páginas web.",
        "gatilhos": ["css", "c s s", "estilo web", "folha de estilo", "cs s", "c e s s", "design web"],
        "niveis": {
            "simples": "CSS muda cor, tamanho e espaçamento dos elementos.",
            "media": "Use seletores (.classe, #id) e propriedades (margin, padding, display).",
            "avancada": "Flexbox e Grid para layouts; variáveis, media queries e performance."
        }
    },

    # JAVASCRIPT
    "javascript": {
        "descricao": "💛 JavaScript — comportamento e lógica do front-end; também roda no backend.",
        "gatilhos": ["javascript", "js", "javascrpt", "java script", "js💛", "j s", "javascrĩpt", "js code", "js dev"],
        "niveis": {
            "simples": "JS responde a cliques e muda conteúdo da página.",
            "media": "Manipula DOM, eventos, faz fetch de APIs, e usa async/await.",
            "avancada": "Entenda event loop, closure, hoisting, promises, e patterns."
        }
    },

    # REDES
    "redes": {
        "descricao": "🖧 Redes — como computadores se comunicam (local e internet).",
        "gatilhos": ["redes", "network", "net", "internet", "conexão", "redes 🖧", "nette", "rdês", "wifi", "lan", "wan"],
        "niveis": {
            "simples": "Dispositivos trocam pacotes usando endereços (IP).",
            "media": "Redes usam protocolos (TCP/UDP/HTTP). Roteadores direcionam tráfego.",
            "avancada": "Modelo em camadas (OSI/TCP-IP), VLANs, NAT, DHCP, roteamento dinâmico (OSPF/BGP)."
        }
    },

    # BANCO DE DADOS
    "banco_dados": {
        "descricao": "🗄 Banco de Dados — armazenar e consultar informações estruturadas.",
        "gatilhos": ["banco de dados", "bd", "sql", "database", "db", "banco dados 🗄", "b d", "tabelas", "query"],
        "niveis": {
            "simples": "BD guarda dados: nomes, senhas, produtos.",
            "media": "SQL permite SELECT, INSERT, UPDATE, DELETE; tabelas e relacionamentos.",
            "avancada": "Transações, índices, normalização, ACID, escalabilidade, NoSQL vs SQL."
        }
    },

    # LOGICA E ALGORITMOS
    "logica_algoritmos": {
        "descricao": "🧠 Lógica e Algoritmos — pensar passo a passo e resolver com eficiência.",
        "gatilhos": ["logica", "algoritmo", "algoritmos", "pensar passo a passo", "logica e algoritmos", "lgc", "alg", "algoritmo🧠"],
        "niveis": {
            "simples": "Algoritmo = passos para resolver algo.",
            "media": "Estude estruturas (listas, pilhas, filas), busca e ordenação.",
            "avancada": "Recursão, grafos, árvores, programação dinâmica."
        }
    },

    # HARDWARE
    "hardware": {
        "descricao": "⚙️ Hardware — componentes físicos do computador.",
        "gatilhos": ["hardware", "cpu", "placa-mãe", "gpu", "ram", "hd", "ssd", "componentes", "hardwre", "hardw⚙️"],
        "niveis": {
            "simples": "CPU = cérebro; RAM = memória temporária; HD/SSD = armazenamento.",
            "media": "Placa-mãe conecta tudo; GPU processa gráficos; PSUs alimentam componentes.",
            "avancada": "Barras de barramento, chipset, overclock, thermal throttling."
        }
    },

    # SISTEMAS OPERACIONAIS
    "sistemas_operacionais": {
        "descricao": "🖥️ Sistemas Operacionais — software que gerencia recursos do PC.",
        "gatilhos": ["sistemas operacionais", "so", "windows", "linux", "mac", "s.o.", "os", "sistemas 🖥️"],
        "niveis": {
            "simples": "SO controla programas e acessos ao hardware.",
            "media": "Processos, threads, gerenciamento de memória, sistema de arquivos.",
            "avancada": "Kernel space vs user space, schedulers, virtualização."
        }
    },

    # SEGURANÇA
    "seguranca": {
        "descricao": "🔒 Segurança — proteger dados, sistemas e redes.",
        "gatilhos": ["segurança", "seg", "proteção", "senha", "cybersegurança", "seguranca 🔒", "segurança info", "security"],
        "niveis": {
            "simples": "Proteja senhas e não clique em links suspeitos.",
            "media": "Use autenticação de dois fatores, backups, atualizações regulares.",
            "avancada": "Criptografia, gestão de chaves, pentesting, políticas de segurança."
        }
    },

    # MATEMÁTICA
    "matematica": {
        "descricao": "➗ Matemática aplicada — operações úteis para programação.",
        "gatilhos": ["matematica", "mat", "math", "matemática", "matem", "cálculos", "matematica ➗"],
        "niveis": {
            "simples": "Porcentagem, regra de três e potências básicas.",
            "media": "Logaritmos, exponenciação, conversões bin/hex.",
            "avancada": "Complexidade algorítmica, probabilidade, estatística descritiva."
        }
    },

    # GIT & GITHUB
    "git": {
        "descricao": "🔧 Git — controle de versão; GitHub — hospedagem de repositórios.",
        "gatilhos": ["git", "github", "versionamento", "repos", "git🔧", "controle git", "git hub"],
        "niveis": {
            "simples": "Commit, push e pull: salvar e enviar alterações.",
            "media": "Branches, merges e PRs; fluxo de trabalho: feature → PR → review → merge.",
            "avancada": "Rebase, squash, hooks, CI/CD e gerenciamento de release."
        }
    }

}  # fecha explicacoes