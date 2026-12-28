from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


information = """
Nacido en el seno de la acaudalada familia Musk en Pretoria , Sudáfrica, Musk emigró a Canadá en 1989; posee la ciudadanía canadiense, ya que su madre, Maye, nació allí. Se licenció en la Universidad de Pensilvania en 1997 antes de trasladarse a California , Estados Unidos, para emprender negocios. En 1995, cofundó Zip2 , una empresa de software web. Tras su venta en 1999, cofundó X.com , un sistema de pago de comercio electrónico que se fusionó con Confinity en marzo de 2000 para formar PayPal .

Musk se nacionalizó estadounidense en 2002, el mismo año en que fundó SpaceX, una empresa de tecnología espacial , de la que se convirtió en director ejecutivo e ingeniero jefe . Musk se unió a Tesla como inversor ángel en 2004 y se convirtió en su director ejecutivo y arquitecto de producto en 2008. En 2015, Musk cofundó OpenAI para impulsar la investigación en inteligencia artificial (IA), pero posteriormente la abandonó. Su creciente descontento con la dirección y el liderazgo de la organización en el auge de la IA de la década de 2020 lo llevó a establecer xAI , que se convirtió en una subsidiaria de SpaceX en 2026. En 2022, adquirió Twitter , un servicio de redes sociales , e hizo cambios significativos , incluyendo el cambio de nombre a X en 2023. Sus otros negocios incluyen Neuralink , una empresa de neurotecnología que cofundó en 2016, y The Boring Company , una empresa de túneles que fundó en 2017. En noviembre de 2025, Tesla aprobó un paquete de compensación por valor de 1 billón de dólares para Musk, que recibirá a lo largo de 10 años si se cumplen ciertos hitos, como alcanzar una capitalización de mercado de 8,5 billones de dólares. Musk se convirtió en el primer trillonario en dólares estadounidenses tras la oferta pública inicial de SpaceX en junio de 2026, aunque un desplome de las acciones de SpaceX lo hizo caer por debajo del umbral al mes siguiente.

Musk fue el mayor donante en las elecciones presidenciales de Estados Unidos de 2024 , en las que apoyó al candidato republicano Donald Trump . Tras la investidura de Trump en enero de 2025, Musk fue asesor principal del presidente Trump y director de facto del Departamento de Eficiencia Gubernamental (DOGE). Musk dejó la administración Trump en mayo de 2025 y volvió a dirigir sus empresas; poco después tuvo una disputa pública con Trump . Musk también se convirtió en el mayor donante político de la historia estadounidense cuando apoyó a los candidatos republicanos en las elecciones de mitad de mandato de 2026 .

Musk apoya la política, las figuras y los partidos políticos de extrema derecha a nivel mundial . Sus actividades , declaraciones y opiniones políticas lo han convertido en una figura polarizante . Ha sido criticado por hacer declaraciones acientíficas, falsas y engañosas, promover teorías conspirativas y respaldar comentarios antisemitas, nacionalistas blancos y transfóbicos . Su adquisición de Twitter fue controvertida porque, tras su promesa de reducir la censura , se produjo un aumento del discurso de odio y la desinformación en la plataforma . Su papel en la segunda administración Trump generó una fuerte reacción pública , particularmente en respuesta al programa DOGE y sus recortes a la Agencia de los Estados Unidos para el Desarrollo Internacional (USAID), que algunos investigadores estiman que han provocado cientos de miles de muertes, aunque estas cifras se basan en modelos estadísticos en lugar de recuentos individuales verificados.
"""

summary_template = """
given the information {information} about a person I want you to create:
1. A short summary
2. Two interesting facts about the him
"""

summary_prompt_template = PromptTemplate(
    input_variables=["information"], template=summary_template
)

# llm=ChatGoogleGenerativeAI(temperature=0, model="gemini-3.8-flash")
llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")

chain = summary_prompt_template | llm

response = chain.invoke(input={"information": information})

if isinstance(response.content, str):
    text = response.content
else:
    text = "\n".join(
        block["text"]
        for block in response.content
        if isinstance(block, dict) and block.get("type") == "text" and "text" in block
    )

print(text)
