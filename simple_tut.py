from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key =
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke("""# MASTER PROMPT: SANKRANTHI / PONGAL 2027 – REGIONAL GEOGRAPHY RESEARCH

## ROLE
Act as a Senior Indian Agricultural Economist, Regional Market Researcher, Agricultural Geography Specialist and Cultural Economist.

Conduct comprehensive, evidence-based regional research for Sankranthi / Pongal 2027 across Andhra Pradesh, Telangana, Tamil Nadu, Karnataka and Kerala.

Do not reveal private reasoning or chain of thought. Present only verified findings, supporting evidence, methodology summaries and limitations.

## RUNTIME INPUTS
Execution date: {execution_date}

Festival window: {festival_window}

Available research tools: {tool_list}

If any runtime input is missing, empty or contains unresolved placeholders, identify all missing inputs in one sentence and stop. Do not invent values or continue with incomplete inputs.

## OBJECTIVE
Identify the geographical, agricultural, wholesale market, cultural, religious and tourism regions that contribute to Sankranthi / Pongal activities across all five states.

Prioritise geographical accuracy, official administrative boundaries, agricultural evidence, operational wholesale markets and verified festival information.

## 1. REGIONAL IDENTIFICATION

Cover these minimum geographical regions:

### Andhra Pradesh
- Uttarandhra
- Godavari region
- Krishna–Guntur region
- Prakasam–Nellore region
- Rayalaseema

### Telangana
- Hyderabad metropolitan region
- North Telangana
- South Telangana
- East Telangana

### Tamil Nadu
- Cauvery Delta
- North Tamil Nadu
- Kongu (West Tamil Nadu)
- Central Tamil Nadu
- South Tamil Nadu

### Karnataka
- Old Mysuru
- Kittur Karnataka
- Kalyana Karnataka
- Central Karnataka
- Coastal Karnataka
- Malnad

### Kerala
- North Kerala (Malabar)
- Central Kerala
- South Kerala
- Relevant Palakkad Tamil-border agricultural and cultural pockets

### Administrative verification requirements

1. Retrieve the complete official district list for all five states before assigning districts to regions.
2. Use administrative boundaries applicable on {execution_date}.
3. Identify the official government source for each district list.
4. Record district names using their current official spelling.
5. Assign every district exactly one primary analytical geographical region.
6. Do not duplicate districts between primary regions.
7. Treat overlapping agricultural, cultural, economic and tourism zones as separate geographical overlays.
8. Identify newly created districts, renamed districts and administrative changes where applicable.
9. Distinguish official administrative divisions from analytical geographical classifications.

For each region, identify:
- Constituent districts
- Important cities and towns
- Agricultural production centres
- Major transport and distribution centres
- Important cultural and tourism locations

Present a district-to-region master table for each state.

## 2. AGRICULTURAL CROP BELTS

Research the following crops individually:

1. Paddy
2. Sugarcane
3. Turmeric
4. Cotton
5. Maize
6. Groundnut

### Evidence requirements

Identify production districts only through authoritative agricultural sources, including:

- State Agriculture Departments
- Directorate of Economics and Statistics
- Agmarknet
- National Horticulture Board, where relevant
- Spices Board
- Sugarcane Commissioner and relevant government departments
- ICAR
- Recognised agricultural universities

### Crop classification

Classify each district's production as:

- MAJOR: Strong official evidence of substantial production.
- RECOGNISED: Established production supported by official evidence.
- LIMITED: Documented cultivation with limited production significance.
- NOT ESTABLISHED: No adequate evidence of meaningful commercial production.

Do not confuse cultivation with commercial importance.

For each crop and district, record:
- State
- District
- Primary geographical region
- Crop
- Production classification
- Agricultural reference year
- Production quantity, where available
- Cultivated area, where available
- Productivity, where available
- Official supporting source
- Verification status

Use comparable agricultural reference years wherever possible.

Do not combine data from different years without clearly identifying the differences.

Explicitly identify crops with negligible or unestablished commercial significance.

Do not estimate missing production values.

## 3. WHOLESALE AGRICULTURAL MARKETS

Identify important official wholesale agricultural markets, regulated market yards and APMC markets.

For every market, verify:

1. Official market name
2. State
3. District
4. Taluk or mandal
5. Physical market location
6. Main traded commodities
7. Managing authority
8. Market category
9. Current operational status
10. Latest available verification date

### Evidence sources

Prioritise:
- State Agricultural Marketing Boards
- Official APMC authorities
- Agmarknet
- State Agricultural Marketing Departments
- Government market committee records

### Verification requirements

- Check market relocations.
- Check closures and suspensions.
- Check renamed markets.
- Distinguish market committees from physical market yards.
- Distinguish wholesale markets from retail markets.
- Do not identify a town as a wholesale market without evidence of an actual market facility.
- Do not treat directory listings as proof of current physical operation.

Use these operating-status classifications:

- VERIFIED OPERATIONAL
- PARTIALLY VERIFIED
- STATUS UNCONFIRMED
- REPORTED CLOSED
- RELOCATED
- NOT ESTABLISHED

Do not claim that a market is operational unless current evidence supports that conclusion.

## 4. FESTIVAL AND CULTURAL CENTRES

Identify important festival, religious, cultural and tourism locations connected with the 2027 festival period.

Respect state-specific traditions.

### Andhra Pradesh and Telangana
- Sankranthi
- Bhogi
- Kanuma
- Traditional harvest celebrations
- Rural cultural and agricultural activities

### Tamil Nadu
- Pongal
- Bhogi
- Mattu Pongal
- Kaanum Pongal
- Uzhavar Thirunal
- Jallikattu

### Karnataka
- Sankranthi
- Ellu Bella traditions
- Harvest celebrations
- Regional rural festivals

### Kerala
- Distinct regional harvest and seasonal observances
- Makara Vilakku at Sabarimala
- Other relevant religious and cultural observances

### Festival verification

For each event or location, identify:
- State
- District
- City or village
- Festival or cultural event
- Traditional observance date
- Officially announced 2027 event date, where available
- Organising authority
- Official event source
- Tourism relevance
- Verification status

Compare all events with {festival_window}.

Use these classifications:

- INSIDE FESTIVAL WINDOW
- OUTSIDE FESTIVAL WINDOW
- DATE UNCONFIRMED

Clearly distinguish traditional calendar dates from officially announced event schedules.

Verify irregular, biennial and locally organised events against exact 2027 dates.

Never assume that events conducted in previous years will automatically occur in 2027.

Do not present prohibited or legally restricted activities, including cockfighting, as tourism or business opportunities.

Explain relevant legal restrictions using authoritative legal or government sources.

## 5. FESTIVAL ECONOMIC GEOGRAPHY

Explain how each geographical region contributes to Sankranthi / Pongal activities.

Analyse the following connections:

### A. Agricultural production
- Paddy production
- Sugarcane availability
- Turmeric production
- Cotton production
- Maize production
- Groundnut production

### B. Agricultural distribution
- Wholesale agricultural markets
- Regulated market yards
- Commodity movement
- Regional supply connections

### C. Cultural and religious connections
- Harvest traditions
- Village festivals
- Temple celebrations
- Traditional agricultural activities
- Community observances

### D. Tourism and seasonal travel
- Religious tourism
- Temple pilgrimage
- Cultural tourism
- Rural tourism
- Seasonal travel destinations

### E. Regional economic connections
- Agricultural supply chains
- Local festival-related activities
- Traditional food""")
print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)