from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

from langchain_ollama import ChatOllama
load_dotenv()


def main():
    print("Hello from langchain-course!")
    information ="""Muthuvel Karunanidhi Stalin[a] (born 1 March 1953) is an Indian politician and statesman who served as the eighth chief minister of Tamil Nadu from 2021 to 2026.[1] He became president of the Dravida Munnetra Kazhagam (DMK) on 28 August 2018, after serving as the party's working president from January 2017 to August 2018.

Stalin is the third son of former Tamil Nadu chief minister M. Karunanidhi. He completed his education at Presidency College, Madras, in 1973. He began his political career in the late 1960s and was elected to the DMK's general committee in 1973. He was jailed during the Emergency in 1976. He became the secretary of the party's youth wing in 1982, a post he held for over three decades. He served as the Mayor of Chennai from 1996 to 2002. He has been elected to the Tamil Nadu Legislative Assembly eight times, and served as the state's first Deputy Chief Minister from 2009 to 2011.

Stalin is married to Durga, and their son Udhayanidhi served as the deputy chief minister of Tamil Nadu from 2024 to 2026. In 2009, Anna University conferred an honorary doctorate on Stalin. In 2025, The Indian Express named him as India's 23rd most powerful personality.

Early and personal life
Stalin was born in Chennai, Tamil Nadu, as the third son of M. Karunanidhi, the former Chief Minister of Tamil Nadu, and Dayalu Ammal. He was named after the Soviet Union leader Joseph Stalin.[2][3]

Stalin studied at Madras Christian College Higher Secondary School.[4] He then did a pre-university course at Vivekananda College in Chennai. Later he completed his degree in History from Presidency College, Chennai, in 1973.[5]

Stalin married Durga (alias Shantha) on 20 August 1975. They have two children:[5] a son Udhayanidhi, who served as Deputy Chief Minister of Tamil Nadu from 2024 till 2026.[6] and daughter Senthamarai, an entrepreneur and education professional.[7][8] Stalin describes himself as an atheist.[9][10][11]

Political career
Early career
Stalin began his political career in his early teens when he, with some friends, founded the youth wing of Dravida Munnetra Kazhagam (DMK) in Gopalapuram.[12] At 14 years old, he campaigned for his uncle, Murasoli Maran, in the 1967 Madras State Legislative Assembly election.[13][14] In 1973, he was elected to the general committee of the DMK.[15]

In 1976, Stalin was jailed in Madras Central Prison under the Maintenance of Internal Security Act (MISA) for protesting against the Emergency.[16][17][18] Whilst in police custody, he endured torture which resulted in the death of his fellow prisoner C. Chittibabu.[19][20][21] He wrote his final-year college exams whilst in prison.[3] Stalin remained in custody until the Emergency's end in March 1977, when he and other political prisoners were freed.[18] Testifying before the Justice M. M. Ismail Commission,[22] Stalin said he was beaten and kicked while in custody, and that he was held with several other inmates in a single cell. Counsel for the jail staff disputed these claims during the hearing.[18][22]

Youth wing and MLA
Stalin established the youth wing of the DMK in 1980 and became its secretary in 1982, a post he held for more than four decades.[3] During the 1980s, he travelled across Tamil Nadu to encourage and mentor youth to join active politics.[23] In 1989, he was elected to the Tamil Nadu Legislative Assembly from Thousand Lights Assembly constituency, and represented the constituency five times.[3] In 2003, he became Deputy General Secretary of the DMK.[12]

Mayor of Chennai (1996–2002)
Stalin became the Mayor of Chennai in 1996.[24] As mayor, he initiated the Singara Chennai (Beautiful Chennai) project to improve the city's infrastructure.[3] He modernised the garbage disposal system by giving priority to cleaning works, and implemented development projects in areas such as health, public construction and schools. He built flyovers to address traffic congestion.[25] During his first tenure, nine major flyovers and 49 bridges were constructed at a cost of ₹0.95 billion (US$10 million).[26] He also worked on improving the standard of corporation-run schools to be on par with private schools.[24][27] Parks and fountains were set up at 18 major junctions, 81 parks were renovated, and saplings were planted at Marina Beach.[28] His efforts in improving city infrastructure earned him the title of Managara Thanthai (father of the city).[29]

Stalin was re-elected Mayor for the second time in 2001.[30] In 2002, the chief minister J. Jayalalithaa enacted the Tamil Nadu Municipal Laws (Amendment) Act, which prevented a person from holding two elected posts in the government.[27] Because Stalin was an elected member of the legislative assembly, this law was widely seen as an attempt to remove him as Chennai's mayor.[31] Madras High Court later struck down the law but held as per the City Municipal Corporation Act, 1919, a person cannot be mayor for two consecutive terms, though unlike Stalin, earlier mayors were not directly elected.[29] As a result, Stalin resigned from the post.[32]

Minister and deputy chief minister (2006–2011)
The DMK regained control of the state assembly in the 2006 assembly elections. Stalin became the minister for rural development and local administration in the Government of Tamil Nadu, and retained this office throughout his term. During his tenure, he expanded women's self-help groups across the state by establishing 175,493 new ones. He also established drinking water projects such as the Hogenakkal and Ramanathapuram water schemes.[14][27] In 2008, he became the DMK's treasurer.[12]

On 29 May 2009, the Governor of Tamil Nadu Surjit Singh Barnala appointed Stalin the state's deputy chief minister.[33][34][35] During his tenure, on 23 February 2011, the Government of Tamil Nadu received a special award for the best state among the largest states in India, and the diamond state award for best state in civil safety, drinking water and sanitation, and women's development.[36] The state also won the most number of Nirmal Gram Awards for its exceptional role in maintaining sanitation in villages during Stalin's tenure as the minister of rural development.[37]

Opposition leader and DMK president (2016–2021)
In 2013, Karunanidhi announced Stalin as his successor to head the DMK and confirmed it in 2016.[38][39] Ahead of the 2016 Tamil Nadu Legislative Assembly election, Stalin went on a statewide tour titled Namakku Naame. He won the Kolathur constituency and was appointed opposition leader in the state legislative assembly.[40] In 2017, Stalin went on another Namakku Naame tour.[41] He was appointed as working president in January 2017 when the health of his father, Karunanidhi, started declining. In 2018, Karunanidhi died and Stalin became president of the DMK.[14]

Stalin formed the Secular Progressive Alliance in Tamil Nadu and led the alliance in the state in the 2019 Indian general election.[42][43] The Secular Progressive Alliance won 39 out of 40 Parliament seats, and 12 out of 21 in the assembly by-elections, in the party's first victory since Stalin took charge as the DMK's president.[44][45]

Chief Minister of Tamil Nadu (2021–2026)
Further information: Chief Ministership of M. K. Stalin and M. K. Stalin ministry
Stalin led the campaign for the Secular Progressive Alliance in the 2021 Assembly elections; it won 159 seats out of the 234, with the DMK winning 133 seats, an absolute majority.[46] He was sworn in as the chief minister of Tamil Nadu on 7 May 2021, along with the rest of his cabinet.[47][48] He also served as a member of the business advisory committee and committee on rules in the 16th Tamil Nadu assembly.[49]

After assuming office, Stalin implemented policies offering ₹4,000 (US$43) as one time COVID-19 relief to 20.7 million ration card holders across the state, free bus pass for travel in ordinary intra-city buses for women and reducing the retail price of Aavin milk.[50][51][52] However, the Tamil Nadu Milk Producers Association claimed that the decision to reduce the retail milk prices caused a significant financial loss to Aavin,[53] and urging the chief minister to increase the milk procurement rates.[54] He established a new economic advisory council that included economists Arvind Subramanian, Esther Duflo, Jean Drèze, Raghuram Rajan, and S Narayan.[55]

During the second wave of the COVID-19 pandemic in August 2021, Stalin established a war room to monitor the status of beds, ambulances, and oxygen supply.[56] He visited the ESI medical college hospital against expert advice to meet up with patients getting treatment for COVID-19.[57] The state had the lowest percentage of wastage of COVID-19 vaccines during the free public administration of the same.[58] On 2 September 2021, actor and politician Chiranjeevi met with Stalin to commend him on governance efficacy, and stated that Stalin had proved his mettle in handling the pandemic.[59]

Stalin released the state's first ever standalone agricultural budget on 14 August 2021.[60] Later in the day, he handed appointment orders from the Hindu Religious and Charitable Endowments Department to trained aspirants of all castes as temple priests in August 2021,[61] quoting that Periyar fought for equal rights in worship for all believers in God.[62] On 29 August 2021, he announced that the name of refugee camps of Sri Lankan Tamils would be changed to rehabilitation camps.[63]

In September 2021, Stalin announced Periyar's birthday would be celebrated annually as a 'Social Justice day'.[64] Later in the month, his government withdrew over 5,570 legal cases filed by the previous government in the past ten years including cases against some journalists and those who were involved in protests against the new farm laws and the Citizenship Amendment Act promulgated by the union government, and various government projects such as Kaveri delta coal-bed methane project, India-based Neutrino Observatory, Kudankulam Nuclear Power Plant, and Chennai-Salem expressway (ta).[65][66] Later in the month, the Madras High Court commended Stalin for his decision to distribute school bags printed with the photos of his predecessor, and not reprinting them.[67][68] On 18 November 2021, Stalin announced that the state government will bear the expenses of emergency care for all vehicle accident victims for the first 48 hours.[69] In December 2021, he unveiled a real-time dashboard, which provided relevant information from all the government departments to the chief minister.[70]

In March 2022, Stalin launched the 'Naan Mudhalvan' scheme aimed at providing psychological counselling and medical advice to school students.[71] In May 2022, he welcomed the release of A. G. Perarivalan, who was convicted for the assassination of former prime minister Rajiv Gandhi.[72][73][74] On 5 September 2022, he launched a women education support programme titled 'Pudhumai Penn', which offered a monthly stipend of ₹1,000 (US$11) to girls who had completed their schooling in state government schools during their graduation or diploma.[75] The same was extended to boys later under the name of 'Tamil Pudhalavan' scheme on 14 June 2024.[76] On 15 September 2022, his government extended the midday meal scheme in government schools to cover breakfast.[77] Later in the month, he launched the Green Tamil Nadu Mission aimed at increasing the green cover in the state from 23.7% to 33% in the next ten years.[78]

In September 2023, Stalin launched a women's welfare scheme titled 'Magalir Urimai Thittam', which provided a stipend of ₹1,000 (US$11) per month to all women aged 21 years and above, provided their annual household income is less than ₹0.25 million (US$2,700).[79] Following the announcement earlier in 2021 that the state government planned to establish TIDEL neo Parks, information technology parks, at various places across Tamil Nadu, the first such park was opened in 2024.[80][81] In March 2025, Stalin opposed the proposed three-language formula in schools under the National Education Policy, stating that there is "no place for Hindi" in Tamil Nadu.[82][83]

On 4 August 2025, Stalin inaugurated a manufacturing plant of the Vietnamese electric vehicle company, VinFast, at Thoothukudi, with an investment of US$2 billion.[84] In December 2025, the state reported a nominal Gross State Domestic Product of ₹319 billion (US$3.4 billion) at current prices for the financial year 2024–25, registering a 16% y-o-y growth.[85] The real GSDP grew by 11.19%, the first time in 14 years that it had increased by more than ten percent.[86] In February 2026, the Tamil Nadu economic survey projected that the state can become a US$1 trillion economy by 2031,[87] in line with the state government's vision 2030.[88]

On 5 January 2026, the state government announced the re-launch of free laptop distribution scheme for state-run college students, which had been discontinued during the previous government.[89] As per the 2021 Manifesto proposed by Stalin and following protests from state government employees to restore the Old Pension Scheme, which was discontinued in 2003, the government announced the introduction of a new assured pension scheme in January 2026.[90][91] On 9 February 2026, Stalin inaugurated a Tata Motors and Jaguar Land Rover multi-energy vehicle plant in Ranipet, built at a cost of approximately US$1.1 billion (₹9,000 crore).[92]

In April 2026, the union government introduced a constitutional amendment bill to implement a reservation of one third of seats in the Indian parliament and state legislative assemblies to women based on the 2011 census rather than the 2027 census, increase the number of seats in the Lok Sabha from 543 to 850 seats, and carry out a new delimitation of electoral constituencies.[93] Stalin opposed the proposed amendment and called for protests, stating that it would reduce the representation of southern states in parliament due to their comparatively lower population growth compared to the northern states.[94][95] However, while the union government verbally proposed a guarantee of 50% pro-rata increase uniformly for all states,[93] which would have marginally improved the proportion of representation of southern states,[96] the opposition protested the failure to include such terms in the original draft, and the coupling of women's reservation with the delimitation bill,[93] and the bill was subsequently defeated in the Lok Sabha on 17 April 2026.[97] For 2025–26, the real GSDP real economy growth rate was reported at 10.83% per the data released by the Union Ministry of Statistics and Programme Implementation.[98]

Following the defeat of the Stalin-led Secular Progressive Alliance in the 2026 Tamil Nadu Legislative Assembly election, Stalin submitted his resignation as the chief minister on 4 May 2026.[99]
    """
    summary_template=f"""
    given the information {information} abou a person I want you to create:
    1. A short summary
    2. tow interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )
    #llm = ChatOpenAI(temperature=0,model="gpt-5.2")
    llm = ChatOllama(temperature=0,model="gemma3:latest")

    chain=summary_prompt_template|llm
    response=chain.invoke(input={"information":information})
    print(response.content)
if __name__ == "__main__":
    main()
