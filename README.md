# Dependências
	- Python 3.13
	- Docker
	- UV

# Como rodar
	- Rodar serviços do docker-compose

# Estrutura de pastas:
	- **SRC**: onde vai ter todo código fonte
		- **Core**: camada onde vai ficar toda a lógica das funcionalidades
			- **API**: camada onde vão estar as estruturas próprias de uma api
				- **Routes**: camada que vai disponibilizar as rotas
				- **Controllers**: camada que manipula e trata os dados de entrada preparando estes para a camada de service
				- **Services**: camada com a regra de negócio das funcionalidades
			- **Workers**: funcionalidades que vão rodar sem parar
			- **Schedules**: funcionalidades que são agendadas
		- **DB/Database**: onde vai estar toda lógica para conexão e consumo de bancos de dado
			- **Connections**: camada responsável por estabelecer conexão com os bancos de dados
			- **Repositories**: camada responsável por ter as queries dos bancos de dados
		- **APIs**: onde vão ser estabelecidas conexões com outras APIs
			- **Providers**: camada responsável por estabelecer conexão com outra API
			- **Requests**: camada responsável por ter as requisições para outra API
		- **Messaging**: onde vai ser estabelecido conexão com um serviço de mensageria
			- **Providers**: camada responsável por estabelecer conexão com outro serviço de mensageria
			- **Pubsubs**: camada responsável por estabelecer a relação (Publish / Subscript) com os serviços de mensageria
		- **Caches**: onde vão ficar os caches de informações
			- **Applications**: caches de requisições para aplicações
			- **Databases**: caches de dados vindos de bancos de dados
		- **Adapters**: adapters para desacoplar o Atena de outras aplicações e bibliotecas
			- **Applications**: adapters para desacoplar de outras aplicações
			- **Libraries**: adapters para desacoplar de bibliotecas
		- **Types**: onde ficaram as tipagens (Classes e Enums) do projeto Atena 
			- **Classes**
			- **Enums**
		- **Utils**: onde ficaram funções utilitárias do projeto
			- **Mapping**: funções de mapeamento para mapear modelos iguais mas com nomes diferentes por conta do fornecimento não ser padronizado entre APIs
